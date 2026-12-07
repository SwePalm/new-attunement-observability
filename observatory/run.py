"""One weekly run: one cohort of themes through the whole chain.

A run is resumable by design. Every step writes a file when it finishes,
and a step whose file exists is skipped, so starting the same run again
after a stop (budget reached, laptop closed, one theme failed) only does
what is missing. Nothing is done twice and nothing is silently skipped.
"""

from __future__ import annotations

import asyncio
import json
import subprocess
from datetime import date
from pathlib import Path

from . import METHOD_VERSION, steps
from .backend import Backend, Budget, StepFailed
from .config import Config

CHAIN = ["grading.md", "question.md", "exploration.md", "scenario.md", "bets.md"]


def load_state(run_dir: Path) -> dict | None:
    path = run_dir / "run.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def folder_of(state: dict) -> str:
    """The run's folder name under output/. Usually the date; a second run on
    the same day gets a suffix (2026-12-07-2) while run_date stays the true date."""
    return state.get("folder", state["run_date"])


def all_runs(cfg: Config) -> list[dict]:
    """Every v3 run on disk, oldest first."""
    states = [load_state(p.parent) for p in sorted(cfg.output_dir.glob("*/run.json"))]
    return [s for s in states if s]


def next_cohort(cfg: Config) -> str:
    """The cohort that has waited longest. Never-run cohorts go first, in file order."""
    last_run = {name: "" for name in cfg.cohorts}
    for state in all_runs(cfg):
        if state.get("cohort") in last_run:
            last_run[state["cohort"]] = max(last_run[state["cohort"]], state["run_date"])
    return min(cfg.cohorts, key=lambda name: last_run[name])


def unfinished_run(cfg: Config) -> dict | None:
    for state in reversed(all_runs(cfg)):
        if state["status"] in ("running", "paused"):
            return state
    return None


def git_sha(root: Path) -> str:
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=root,
                              capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return "unknown"


def plan(cfg: Config, *, cohort: str | None = None, themes: list[str] | None = None,
         run_date: str | None = None) -> dict:
    """Decide what this invocation works on: resume, or start a new run."""
    pending = unfinished_run(cfg)
    if pending and not (cohort or themes or run_date):
        return pending
    if run_date:                        # an explicit date names one specific run
        folder = run_date
        existing = load_state(cfg.output_dir / folder)
        if existing:
            return existing
    else:                               # otherwise: today, in the first free folder
        run_date = folder = date.today().isoformat()
        n = 1
        while (cfg.output_dir / folder).exists():
            n += 1
            folder = f"{run_date}-{n}"
    if themes:
        unknown = [t for t in themes if t not in cfg.themes]
        if unknown:
            raise SystemExit(f"Unknown theme(s): {', '.join(unknown)}")
        cohort_name = "custom"
    else:
        cohort_name = cohort or next_cohort(cfg)
        if cohort_name not in cfg.cohorts:
            raise SystemExit(f"Unknown cohort '{cohort_name}'. Choose from: {', '.join(cfg.cohorts)}")
        themes = cfg.cohorts[cohort_name]
    return {
        "method_version": METHOD_VERSION, "run_date": run_date, "folder": folder,
        "cohort": cohort_name,
        "themes": list(themes), "models": dict(cfg.models), "git_sha": git_sha(cfg.root),
        "status": "running", "spent_usd": 0.0, "costs": {}, "blocked": {},
    }


async def execute(cfg: Config, backend: Backend, state: dict, *, log=print) -> dict:
    run_dir = cfg.output_dir / folder_of(state)
    run_dir.mkdir(parents=True, exist_ok=True)
    budget = Budget(cfg.per_run_usd, cfg.per_call_usd, state.get("spent_usd", 0.0))
    state["status"], state["blocked"] = "running", {}

    def save() -> None:
        state["spent_usd"] = round(budget.spent, 4)
        steps.write_json(run_dir / "run.json", state)
        steps.write(run_dir / "RUN.md", summary(cfg, state, run_dir))

    def on_cost(label: str, usd: float, reply=None) -> None:
        # One line per model call, so a surprising bill can be traced to the
        # call that caused it and to input versus output tokens.
        state.setdefault("calls", []).append(
            {"call": label, "usd": round(usd, 4), **((reply.tokens or {}) if reply else {})})
        theme, _, step = label.partition("/")
        step = step.split("-")[0]
        per_theme = state["costs"].setdefault(theme, {})
        per_theme[step] = round(per_theme.get(step, 0.0) + usd, 4)
        save()

    ctx = steps.Ctx(cfg=cfg, backend=backend, budget=budget,
                    run_date=state["run_date"], on_cost=on_cost)
    save()
    gate = asyncio.Semaphore(cfg.parallel)
    out_of_budget = asyncio.Event()

    async def guarded(theme: str, step: str, work):
        """Run one step unless its file exists; turn failures into a block note."""
        if out_of_budget.is_set():
            return False
        try:
            log(f"  {theme}: {step}")
            await work()
            return True
        except Budget.Reached:
            out_of_budget.set()
        except StepFailed as failure:
            if "uthentication" in str(failure) or "API key" in str(failure):
                out_of_budget.set()     # a bad key fails every call; stop at the first
                state["blocked"]["setup"] = f"{failure}. Check the key in .env."
                return False
            state["blocked"][f"{theme}/{step}"] = str(failure)
            log(f"  {theme}: BLOCKED at {step}: {failure}")
        return False

    async def theme_chain(theme: str) -> None:
        out = run_dir / theme
        async with gate:
            # Grading and imagining are independent: a failed grade is noted
            # and retried next time, but does not hold the deep dive back.
            if not (out / "grading.md").exists():
                await guarded(theme, "grade", lambda: steps.grade(ctx, theme, out))
            if not (out / "question.md").exists():
                if not await guarded(theme, "question", lambda: steps.question(ctx, theme, out)):
                    return
            asked = json.loads((out / "question.json").read_text(encoding="utf-8"))["question"]
            if not (out / "exploration.md").exists():
                if not await guarded(theme, "explore", lambda: steps.explore(ctx, theme, out, asked)):
                    return
            if not (out / "scenario.md").exists():
                text = (out / "exploration.md").read_text(encoding="utf-8")
                await guarded(theme, "scenario", lambda: steps.scenario(ctx, theme, out, text))

    log(f"Run {folder_of(state)}, cohort {state['cohort']}: {', '.join(state['themes'])}")
    await asyncio.gather(*(theme_chain(t) for t in state["themes"]))

    # Bets go one theme at a time, so each sees the claims the last one logged.
    for theme in state["themes"]:
        out = run_dir / theme
        if (out / "scenario.md").exists() and not (out / "bets.md").exists():
            text = (out / "scenario.md").read_text(encoding="utf-8")
            await guarded(theme, "bets", lambda: steps.bets(ctx, theme, out, text))

    done = all((run_dir / t / f).exists() for t in state["themes"] for f in CHAIN)
    state["status"] = ("complete" if done else "paused")
    if out_of_budget.is_set() and "setup" not in state["blocked"]:
        log(f"Paused: this run's budget of ${cfg.per_run_usd:.2f} is spent. To continue it, "
            "run again with a higher cap, for example: --budget "
            f"{cfg.per_run_usd + 15:.0f}")
    save()
    log(f"Status: {state['status']}, spent ${budget.spent:.2f}. See {run_dir / 'RUN.md'}")
    return state


def summary(cfg: Config, state: dict, run_dir: Path) -> str:
    """RUN.md: the page to read when reviewing a run."""
    lines = [
        f"# Run {folder_of(state)}", "",
        f"- Method version: {state['method_version']} (git {state['git_sha']})",
        f"- Cohort: {state['cohort']}",
        f"- Models: " + ", ".join(f"{k} = {v}" for k, v in state["models"].items()),
        f"- Status: {state['status']}",
        f"- Spent: ${state['spent_usd']:.2f} of ${cfg.per_run_usd:.2f} (SDK estimate)", "",
        "| theme | grade | question | explore | scenario | bets | cost |",
        "|---|---|---|---|---|---|---|",
    ]
    for theme in state["themes"]:
        marks = ["done" if (run_dir / theme / f).exists() else "" for f in CHAIN]
        cost = sum(state["costs"].get(theme, {}).values())
        lines.append(f"| {theme} | " + " | ".join(marks) + f" | ${cost:.2f} |")
    if state.get("calls"):
        lines += ["", "## Where the money went", "",
                  "| step | calls | cost | tokens in | tokens out |", "|---|---|---|---|---|"]
        steps_seen: dict[str, list] = {}
        for call in state["calls"]:
            name = call["call"].partition("/")[2]
            name = "explore, asking" if name.endswith("-ask") else \
                   "explore, answering" if name.startswith("explore") else name
            row = steps_seen.setdefault(name, [0, 0.0, 0, 0])
            row[0] += 1
            row[1] += call["usd"]
            row[2] += call.get("input", 0) + call.get("cache_read", 0) + call.get("cache_write", 0)
            row[3] += call.get("output", 0)
        lines += [f"| {n} | {r[0]} | ${r[1]:.2f} | {r[2]:,} | {r[3]:,} |" for n, r in steps_seen.items()]
    if state["blocked"]:
        lines += ["", "## Blocked", ""]
        lines += [f"- **{where}**: {why}" for where, why in state["blocked"].items()]
        lines += ["", "Run `python -m observatory run` again to retry the blocked steps."]

    tally = {g: 0 for g in ("open", "confirmed", "decayed", "falsified", "expired")}
    resolved = []
    for theme in state["themes"]:
        path = run_dir / theme / "grading.json"
        if path.exists():
            for g in json.loads(path.read_text(encoding="utf-8"))["grades"]:
                tally[g["grade"]] += 1
                if g["grade"] != "open":
                    resolved.append(g)
    if sum(tally.values()):
        lines += ["", "## Scorecard", "", ", ".join(f"{k} {v}" for k, v in tally.items()), ""]
        lines += [f"- {g['id']}: {g['grade']} ({g.get('timing') or 'timing not given'})" for g in resolved]

    asked = [(t, run_dir / t / "question.json") for t in state["themes"]]
    asked = [(t, json.loads(p.read_text(encoding="utf-8"))["question"]) for t, p in asked if p.exists()]
    if asked:
        lines += ["", "## Questions asked", ""] + [f"- **{t}**: {q}" for t, q in asked]
    return "\n".join(lines)
