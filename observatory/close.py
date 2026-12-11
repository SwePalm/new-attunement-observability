"""Closing a cycle, and running comparison lanes.

After four weekly runs every theme has a fresh scenario. Closing the cycle
steps back from the single themes:

    calibration   what did this cycle's grades teach the pipeline about itself
    delta report  the receipts: how past claims fared, what is on the clock
    frameworks    each listed model maps the same 22 scenarios into five waves
    meta          where those frameworks agree, diverge and drift
    outlook       the essay

Like a weekly run, a close skips whatever already exists on disk.
"""

from __future__ import annotations

import asyncio
import json
import re
from datetime import date
from pathlib import Path

from . import METHOD_VERSION, calibration, ledger as L, steps
from .backend import Backend, Budget, StepFailed
from .config import Config
from .run import all_runs, folder_of


def slug(model: str) -> str:
    return re.sub(r"[^a-z0-9.]+", "-", model.lower()).strip("-")


def latest_dives(cfg: Config) -> dict[str, dict]:
    """The newest finished deep dive for every theme, across all v3 runs."""
    found: dict[str, dict] = {}
    for state in reversed(all_runs(cfg)):
        for theme in state["themes"]:
            folder = cfg.output_dir / folder_of(state) / theme
            if theme not in found and (folder / "scenario.md").exists():
                found[theme] = {
                    "run": state["run_date"], "folder": folder,
                    "question": json.loads((folder / "question.json").read_text(encoding="utf-8"))["question"],
                    "scenario": (folder / "scenario.md").read_text(encoding="utf-8"),
                }
    return {t: found[t] for t in cfg.themes if t in found}


def corpus(dives: dict[str, dict]) -> str:
    return "\n\n---\n\n".join(
        f"THEME: {theme.capitalize()}\nQUESTION: {d['question']}\n\n{d['scenario'].strip()}"
        for theme, d in dives.items())


def cycles(cfg: Config) -> list[dict]:
    paths = sorted(cfg.output_dir.glob("cycle-*/cycle.json"))
    return [json.loads(p.read_text(encoding="utf-8")) for p in paths]


def grading_digest(cfg: Config, since: str) -> tuple[str, dict[str, int]]:
    """Everything graded after `since`, compact enough to hand to a model."""
    tally = {g: 0 for g in L.GRADES}
    lines: list[str] = []
    for state in all_runs(cfg):
        if state["run_date"] <= since:
            continue
        for theme in state["themes"]:
            path = cfg.output_dir / folder_of(state) / theme / "grading.json"
            if not path.exists():
                continue
            result = json.loads(path.read_text(encoding="utf-8"))
            for g in result["grades"]:
                tally[g["grade"]] += 1
                if g["grade"] != "open":
                    lines.append(f"- {g['id']} (logged {g.get('logged', '?')}, graded {result['date']}): "
                                 f"{g['grade']}, {g.get('timing') or 'timing not given'}. {g['note']} "
                                 f"{L.source_tag(g.get('source_url', ''), g.get('source_date', ''))}")
            lines += [f"- one event, several claims: {e['event']}: {', '.join(e['claim_ids'])}"
                      for e in result.get("events", [])]
            lines += [f"- surprise ({theme}): {s}" for s in result.get("surprises", [])]
    counts = "Totals: " + ", ".join(f"{k} {v}" for k, v in tally.items())
    return counts + "\n" + ("\n".join(lines) or "- nothing resolved"), tally


def bets_digest(cfg: Config, since: str) -> str:
    lines = []
    for state in all_runs(cfg):
        if state["run_date"] <= since:
            continue
        for theme in state["themes"]:
            path = cfg.output_dir / folder_of(state) / theme / "bets.json"
            if path.exists():
                data = json.loads(path.read_text(encoding="utf-8"))
                lines += [f"- {cid} (by {b['resolve_by']}): {b['claim']}"
                          for cid, b in zip(data["ids"], data["bets"])]
    return "\n".join(lines) or "- none"


def all_claim_ids(cfg: Config) -> set[str]:
    ids: set[str] = set()
    for path in cfg.ledger_dir.glob("*.md"):
        if path.stem not in ("README", "CALIBRATION"):
            book = L.load(path)
            ids |= {c.id for c in book.open + book.resolved}
    return ids


async def close(cfg: Config, backend: Backend, *, partial: bool = False, log=print) -> dict:
    history = cycles(cfg)
    today = date.today().isoformat()
    # Continue a close that ran out of budget, or one already started today.
    # Any other earlier close is finished business, even if it was partial.
    pending = (next((c for c in reversed(history) if c["status"] in ("paused", "running")), None)
               or next((c for c in history if c["close_date"] == today), None))
    finished = [c for c in history if c is not pending and c["close_date"] != today]
    state = pending or {
        "method_version": METHOD_VERSION, "close_date": today,
        "since": finished[-1]["close_date"] if finished else "",
        "models": {"reflect": cfg.models["reflect"], "framework": list(cfg.framework_models)},
        "status": "running", "spent_usd": 0.0, "notes": [],
    }
    out = cfg.output_dir / f"cycle-{state['close_date']}"
    out.mkdir(parents=True, exist_ok=True)
    previous = cfg.output_dir / f"cycle-{finished[-1]['close_date']}" if finished else None
    budget = Budget(cfg.per_close_usd, cfg.per_call_usd, state["spent_usd"])
    state["notes"] = []
    state["status"] = "running"      # a paused close gets a fresh attempt

    def save() -> None:
        state["spent_usd"] = round(budget.spent, 4)
        steps.write_json(out / "cycle.json", state)

    ctx = steps.Ctx(cfg=cfg, backend=backend, budget=budget, run_date=state["close_date"],
                    on_cost=lambda label, usd, reply=None: save())
    dives = latest_dives(cfg)
    state["themes_covered"] = len(dives)
    state["sources"] = {t: d["run"] for t, d in dives.items()}
    save()
    missing = [t for t in cfg.themes if t not in dives]
    grading, tally = grading_digest(cfg, state["since"])

    def read_previous(name: str) -> str:
        path = previous / name if previous else None
        return path.read_text(encoding="utf-8") if path and path.exists() else "None."

    async def attempt(name: str, work) -> None:
        if state["status"] == "paused":
            return
        try:
            log(f"  {name}")
            await work()
        except Budget.Reached as stop:
            state["status"] = "paused"
            state["notes"].append(f"{stop}. To continue, close again with a higher cap, "
                                  f"for example: --budget {cfg.per_close_usd + 10:.0f}")
        except StepFailed as failure:
            state["notes"].append(f"{name}: {failure}")
            log(f"  BLOCKED {name}: {failure}")

    log(f"Closing cycle {state['close_date']}: {len(dives)} of {len(cfg.themes)} themes have a scenario")

    async def do_calibration() -> None:
        memo_path = cfg.ledger_dir / "CALIBRATION.md"
        reply = await ctx.ask("cycle/calibrate", ctx.prompt(
            "calibrate", memo=memo_path.read_text(encoding="utf-8"), grading=grading,
            max_active=calibration.MAX_ACTIVE), role="reflect", effort="reflect", schema=calibration.SCHEMA)
        changes = calibration.apply(memo_path, reply.data, state["close_date"], all_claim_ids(cfg))
        steps.write(out / "calibration.md", f"# Calibration pass, {state['close_date']}\n\n"
                    + "\n".join(f"- {c}" for c in changes))

    if not (out / "calibration.md").exists():
        if sum(v for k, v in tally.items() if k != "open") == 0:
            steps.write(out / "calibration.md",
                        f"# Calibration pass, {state['close_date']}\n\n- skipped: nothing resolved this cycle")
        else:
            await attempt("calibration", do_calibration)

    async def do_delta() -> None:
        memo = (cfg.ledger_dir / "CALIBRATION.md").read_text(encoding="utf-8")
        reply = await ctx.ask("cycle/delta", ctx.prompt(
            "delta", grading=grading, bets=bets_digest(cfg, state["since"]),
            calibration=steps.active_heuristics(memo), previous=read_previous("delta-report.md")),
            role="reflect", effort="reflect")
        steps.write(out / "delta-report.md", reply.text)

    if not (out / "delta-report.md").exists():
        await attempt("delta report", do_delta)

    if missing and not partial:
        state["notes"].append(
            f"frameworks and outlook skipped: no scenario yet for {', '.join(missing)}. "
            "Finish the weekly runs, or close with --partial.")
    else:
        text = corpus(dives)

        async def do_framework(model: str) -> None:
            reply = await ctx.ask(f"cycle/framework-{slug(model)}", ctx.prompt(
                "framework", count=len(dives), scenarios=text), model=model, effort="reflect")
            steps.write(out / "frameworks" / f"{slug(model)}.md", reply.text)

        todo = [m for m in cfg.framework_models if not (out / "frameworks" / f"{slug(m)}.md").exists()]
        await asyncio.gather(*(attempt(f"framework by {m}", lambda m=m: do_framework(m)) for m in todo))

        written = sorted((out / "frameworks").glob("*.md")) if (out / "frameworks").exists() else []

        async def do_meta() -> None:
            joined = "\n\n---\n\n".join(
                f"FRAMEWORK BY MODEL: {p.stem}\n\n{p.read_text(encoding='utf-8').strip()}" for p in written)
            reply = await ctx.ask("cycle/meta", ctx.prompt(
                "meta", count=len(written), themes=len(dives), frameworks=joined,
                previous=read_previous("meta.md")), role="reflect", effort="reflect")
            steps.write(out / "meta.md", reply.text)

        if len(written) >= 2 and not (out / "meta.md").exists():
            await attempt("meta-analysis", do_meta)

        async def do_outlook() -> None:
            reply = await ctx.ask("cycle/outlook", ctx.prompt(
                "outlook", count=len(dives), scenarios=text, words="2,500 to 3,500"), role="reflect", effort="reflect")
            steps.write(out / "outlook.md", reply.text)

        if not (out / "outlook.md").exists():
            await attempt("outlook", do_outlook)

    if state["status"] != "paused":
        state["status"] = "complete" if not state["notes"] else "incomplete"
    save()
    for note in state["notes"]:
        log(f"Note: {note}")
    log(f"Status: {state['status']}, spent ${budget.spent:.2f}. See {out}")
    return state


async def lane(cfg: Config, backend: Backend, model: str, *, themes: list[str] | None = None,
               log=print) -> dict:
    """Let another model explore the same questions.

    The question is held constant and only the explorer changes, so the
    two explorations and scenarios can be read side by side as a comparison
    of how each model imagines. Results land next to the main ones, under
    <run>/<theme>/lanes/<model>/, and never touch the ledger.
    """
    dives = latest_dives(cfg)
    chosen = [t for t in (themes or list(dives)) if t in dives]
    budget = Budget(cfg.per_run_usd, cfg.per_call_usd)
    gate = asyncio.Semaphore(cfg.parallel)
    report = {"model": model, "done": [], "blocked": {}}

    async def one(theme: str) -> None:
        dive = dives[theme]
        out = dive["folder"] / "lanes" / slug(model)
        ctx = steps.Ctx(cfg=cfg, backend=backend, budget=budget, run_date=dive["run"])
        async with gate:
            try:
                log(f"  {theme}: exploring with {model}")
                if not (out / "exploration.md").exists():
                    await steps.explore(ctx, theme, out, dive["question"], model=model)
                if not (out / "scenario.md").exists():
                    await steps.scenario(ctx, theme, out,
                                         (out / "exploration.md").read_text(encoding="utf-8"), model=model)
                report["done"].append(theme)
            except (StepFailed, Budget.Reached) as stop:
                report["blocked"][theme] = str(stop)

    await asyncio.gather(*(one(t) for t in chosen))
    report["spent_usd"] = round(budget.spent, 2)
    log(f"Lane {model}: {len(report['done'])} done, {len(report['blocked'])} blocked, "
        f"spent ${budget.spent:.2f}")
    for theme, why in report["blocked"].items():
        log(f"  {theme}: {why}")
    return report
