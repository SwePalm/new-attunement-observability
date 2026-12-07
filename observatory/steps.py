"""The steps of the method, one function each.

Read this file top to bottom and you have read the method:

    grade      check this theme's old claims against reality      (research)
    question   find the question the theme needs asked now        (imagination)
    explore    five loops of question and answer                  (imagination)
    scenario   turn the exploration into one lived world          (imagination)
    bets       commit the scenario to claims reality can grade    (research)

One rule shapes all of it: evidence flows downstream only. The imagination
steps see the theme, the lens and what came before them in the same chain.
They never see the ledger, the grades or the calibration memo. Accountability
is attached after the imagining is done (bets), not before, so the model's
picture of the future is its own and the ledger scores that picture.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from . import ledger as L
from .backend import Backend, Budget, Reply, StepFailed, clean, clean_data
from .config import Config

# --- shapes the research steps must answer in --------------------------------

QUESTION_SCHEMA = {
    "type": "object",
    "properties": {
        "question": {"type": "string"},
        "shifts": {"type": "array", "items": {
            "type": "object",
            "properties": {"what": {"type": "string"}, "url": {"type": "string"},
                           "date": {"type": "string", "description": "Mon YYYY"}},
            "required": ["what", "url", "date"]}},
        "why_now": {"type": "string"},
    },
    "required": ["question", "shifts", "why_now"],
}

GRADE_SCHEMA = {
    "type": "object",
    "properties": {
        "grades": {"type": "array", "items": {
            "type": "object",
            "properties": {
                "id": {"type": "string"},
                "grade": {"type": "string", "enum": list(L.GRADES)},
                "timing": {"type": "string",
                           "enum": ["", "retrodiction", "forward, pre-announced", "forward"]},
                "note": {"type": "string"},
                "source_url": {"type": "string"},
                "source_date": {"type": "string", "description": "Mon YYYY"}},
            "required": ["id", "grade", "note"]}},
        "events": {"type": "array", "items": {
            "type": "object",
            "properties": {"event": {"type": "string"},
                           "claim_ids": {"type": "array", "items": {"type": "string"}}},
            "required": ["event", "claim_ids"]}},
        "surprises": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["grades"],
}

BETS_SCHEMA = {
    "type": "object",
    "properties": {
        "bets": {"type": "array", "items": {
            "type": "object",
            "properties": {
                "claim": {"type": "string",
                          "description": "actor + observable event + by when, one sentence"},
                "tests": {"type": "string",
                          "description": "which part of the scenario this bet tests"},
                "resolve_by": {"type": "string", "description": "YYYY-MM"},
                "baseline": {"type": "string",
                             "description": "what is true today about the thing the bet measures"},
                "baseline_url": {"type": "string"},
                "baseline_date": {"type": "string", "description": "Mon YYYY"},
                "pre_announced": {"type": "boolean"}},
            "required": ["claim", "tests", "resolve_by", "baseline",
                         "baseline_url", "baseline_date", "pre_announced"]}},
    },
    "required": ["bets"],
}


# --- shared plumbing ---------------------------------------------------------

@dataclass
class Ctx:
    """What every step needs: settings, a model to call, a budget, the date."""

    cfg: Config
    backend: Backend
    budget: Budget
    run_date: str
    on_cost: callable = lambda label, usd, reply=None: None

    def prompt(self, name: str, **values) -> str:
        """Load prompts/<name>.md and fill its {placeholders}.

        Uses plain replacement, not str.format, because scenarios and
        transcripts are full of braces that format would choke on.
        """
        text = (self.cfg.prompts_dir / f"{name}.md").read_text(encoding="utf-8")
        values.setdefault("lens", (self.cfg.prompts_dir / "lens.md").read_text(encoding="utf-8").strip())
        values.setdefault("date", self.run_date)
        values.setdefault("words", self.cfg.answer_words)
        missing = set(re.findall(r"\{([a-z_]+)\}", text)) - set(values)
        if missing:
            raise ValueError(f"prompts/{name}.md needs values for: {sorted(missing)}")
        # Fill in one pass, so braces inside a filled-in value are left alone.
        text = re.sub(r"\{([a-z_]+)\}", lambda m: str(values[m.group(1)]), text)
        return text.strip()

    async def ask(self, label: str, prompt: str, *, role: str = "imagine", model: str | None = None,
                  web: bool = False, schema: dict | None = None, effort: str | None = None) -> Reply:
        """One model call, with the budget checked before and charged after."""
        allowance = self.budget.allowance()
        try:
            reply = await self.backend.ask(
                prompt=prompt, model=model or self.cfg.models[role], web=web, schema=schema,
                max_usd=allowance, effort=self.cfg.effort.get(effort) if effort else None)
        except StepFailed as failure:
            self.budget.add(failure.cost_usd)
            self.on_cost(label, failure.cost_usd)
            raise
        self.budget.add(reply.cost_usd)
        self.on_cost(label, reply.cost_usd, reply)
        # House style is applied here, once, whichever provider answered.
        reply.text, reply.data = clean(reply.text), clean_data(reply.data)
        return reply

    async def ask_checked(self, label: str, prompt: str, schema: dict, check, **kw) -> dict:
        """Ask for data, validate it in code, and allow one correction round.

        `check` returns a list of problems in plain words. If there are any,
        they are sent back once. A second failure stops the step: bad data
        never reaches the ledger.
        """
        reply = await self.ask(label, prompt, schema=schema, **kw)
        problems = check(reply.data)
        if problems:
            fix = (prompt + "\n\nYour previous answer was rejected by the ledger's checks:\n"
                   + "\n".join(f"- {p}" for p in problems[:25])
                   + "\n\nPrevious answer:\n" + json.dumps(reply.data, ensure_ascii=False)
                   + "\n\nReturn the complete corrected answer.")
            reply = await self.ask(label, fix, schema=schema, **kw)
            problems = check(reply.data)
        if problems:
            raise StepFailed(f"{label}: still invalid after one correction: {problems[0]}")
        return reply.data


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip("\n") + "\n", encoding="utf-8")


def write_json(path: Path, data) -> None:
    write(path, json.dumps(data, indent=2, ensure_ascii=False))


# --- grade -------------------------------------------------------------------

async def grade(ctx: Ctx, theme: str, out: Path) -> dict:
    """Check every live open claim for a theme and record the result.

    Writes grading.json (data, read by the cycle close) and grading.md (for
    you), and appends the grades to ledger/<theme>.md.
    """
    book = L.load(ctx.cfg.ledger_dir / f"{theme}.md")
    todo = [c for c in book.live if not c.graded_on(ctx.run_date)]
    result = {"theme": theme, "date": ctx.run_date, "grades": [], "events": [], "surprises": []}
    if todo:
        listing = "\n\n".join(_claim_for_grading(c) for c in todo)
        ids = {c.id for c in todo}

        def check(data):
            return L.validate_grades(ids, data.get("grades", []))

        result.update(await ctx.ask_checked(
            f"{theme}/grade", ctx.prompt("grade", theme=theme, claims=listing),
            GRADE_SCHEMA, check, role="research", web=True))
        logged = {c.id: c.logged for c in todo}
        for g in result["grades"]:
            g["logged"] = logged.get(g["id"], "")
        L.apply_grades(book, result["grades"], ctx.run_date)
        L.save(book)
    write_json(out / "grading.json", result)
    write(out / "grading.md", render_grading(result))
    return result


def _claim_for_grading(claim: L.Claim) -> str:
    last = claim.grade_lines[-1] if claim.grade_lines else "never graded"
    parts = [f"{claim.id}", f"Claim: {claim.text}",
             f"Logged {claim.logged}, resolve by {claim.resolve_by}"]
    if claim.fields.get("Baseline"):
        parts.append(f"Baseline when logged: {claim.fields['Baseline']}")
    parts.append(f"Last grade: {last}")
    return "\n".join(parts)


def scorecard(grades: list[dict]) -> dict[str, int]:
    tally = {g: 0 for g in L.GRADES}
    for g in grades:
        tally[g["grade"]] += 1
    return tally


def render_grading(result: dict) -> str:
    tally = scorecard(result["grades"])
    lines = [f"# Grading: {result['theme']}, {result['date']}", "",
             "Scorecard: " + ", ".join(f"{k} {v}" for k, v in tally.items()), ""]
    if not result["grades"]:
        lines.append("No live open claims.")
    resolved = [g for g in result["grades"] if g["grade"] != "open"]
    if resolved:
        lines += ["## Resolved this run", ""]
        for g in resolved:
            lines.append(f"- **{g['id']}**: {g['grade']}, {g.get('timing') or 'timing not given'}. "
                         f"{g['note']} {L.source_tag(g['source_url'], g['source_date'])}")
        lines.append("")
    if result.get("events"):
        lines += ["## One event, several claims", ""]
        lines += [f"- {e['event']}: {', '.join(e['claim_ids'])}" for e in result["events"]]
        lines.append("")
    if result.get("surprises"):
        lines += ["## Surprises", ""] + [f"- {s}" for s in result["surprises"]] + [""]
    still = [g for g in result["grades"] if g["grade"] == "open"]
    if still:
        lines += ["## Still open", ""] + [f"- {g['id']}: {g['note']}" for g in still]
    return "\n".join(lines)


# --- question ----------------------------------------------------------------

async def question(ctx: Ctx, theme: str, out: Path) -> dict:
    """Let the model look at the world and decide what this theme needs asked."""
    asked = previous_questions(ctx.cfg, theme, before=ctx.run_date)
    data = await ctx.ask_checked(
        f"{theme}/question",
        ctx.prompt("question", theme=theme.capitalize(),
                   asked_before="\n".join(f"- {d}: {q}" for d, q in asked) or "- none yet"),
        QUESTION_SCHEMA,
        lambda d: [] if d.get("question", "").strip() and d.get("shifts")
        else ["a question and at least one sourced shift are required"],
        web=True, effort="answer")
    write_json(out / "question.json", data)
    lines = [f"# {data['question'].strip()}", "", f"*{theme.capitalize()}, {ctx.run_date}*", "",
             "## What shifted", ""]
    lines += [f"- {s['what']} {L.source_tag(s['url'], s['date'])}" for s in data["shifts"]]
    lines += ["", "## Why this question, now", "", data["why_now"].strip()]
    write(out / "question.md", "\n".join(lines))
    return data


def previous_questions(cfg: Config, theme: str, before: str, limit: int = 6) -> list[tuple[str, str]]:
    """Questions earlier v3 runs asked for this theme, newest first."""
    found = []
    for path in sorted(cfg.output_dir.glob(f"*/{theme}/question.json"), reverse=True):
        run = path.parent.parent.name
        if run < before:
            found.append((run, json.loads(path.read_text(encoding="utf-8"))["question"].strip()))
    return found[:limit]


# --- explore -----------------------------------------------------------------

_ASK = re.compile(r"LENS:\s*(.+?)\s*\n+\s*QUESTION:\s*(.+)", re.S)


def transcript(theme: str, opening_question: str, opening: str, loops: list[dict]) -> str:
    """The exploration so far, as one readable document.

    The same rendering is shown to the model on every turn and saved as
    exploration.md, so what you read is exactly what the model read.
    """
    parts = [f"# Exploration: {theme.capitalize()}", "", f"**Question:** {opening_question}", "",
             "## Opening", "", opening.strip()]
    for i, loop in enumerate(loops, 1):
        parts += ["", f"## Loop {i}: {loop['lens']}", "", f"**Question:** {loop['question']}"]
        if loop.get("answer"):
            parts += ["", loop["answer"].strip()]
    return "\n".join(parts)


async def explore(ctx: Ctx, theme: str, out: Path, opening_question: str,
                  model: str | None = None) -> str:
    """The heart of the method: an answer, then five loops that deepen it.

    v1 asked one model to play both the curious human and the oracle inside
    a single reply. Here they are two separate calls per loop. The asker
    reads the whole transcript cold and only has to do one thing well: find
    the question that is not obvious, through a lens not yet used. The
    answerer then gets a full reply of its own for each answer.

    Progress is saved after every call, so a stopped run resumes mid-loop.
    """
    state_path = out / "exploration.json"
    state = (json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists()
             else {"question": opening_question, "opening": "", "loops": []})
    name = theme.capitalize()
    total = ctx.cfg.exploration_loops

    if not state["opening"]:
        reply = await ctx.ask(f"{theme}/explore-0",
                              ctx.prompt("explore-open", theme=name, question=opening_question),
                              model=model, effort="answer")
        state["opening"] = reply.text
        write_json(state_path, state)

    while len(state["loops"]) < total or not state["loops"][-1].get("answer"):
        loops = state["loops"]
        if not loops or loops[-1].get("answer"):
            done = transcript(theme, opening_question, state["opening"], loops)
            used = ", ".join(l["lens"] for l in loops) or "none yet"
            prompt = ctx.prompt("explore-ask", transcript=done, n=len(loops) + 1,
                                total=total, lenses_used=used)
            reply = await ctx.ask(f"{theme}/explore-{len(loops) + 1}-ask", prompt, model=model, effort="ask")
            m = _ASK.search(reply.text)
            if not m:  # one retry: the format is two lines, models rarely miss twice
                reply = await ctx.ask(f"{theme}/explore-{len(loops) + 1}-ask", prompt, model=model, effort="ask")
                m = _ASK.search(reply.text)
            if not m:
                raise StepFailed(f"{theme}: the asker did not return LENS and QUESTION lines")
            loops.append({"lens": m.group(1).strip().strip("*").rstrip("."),
                          "question": " ".join(m.group(2).split()).strip("*")})
            write_json(state_path, state)
        current = loops[-1]
        so_far = transcript(theme, opening_question, state["opening"], loops[:-1])
        reply = await ctx.ask(
            f"{theme}/explore-{len(loops)}-answer",
            ctx.prompt("explore-answer", transcript=so_far, loop_lens=current["lens"],
                       loop_question=current["question"]),
            model=model, effort="answer")
        current["answer"] = reply.text
        write_json(state_path, state)

    full = transcript(theme, opening_question, state["opening"], state["loops"])
    write(out / "exploration.md", full)
    return full


# --- scenario ----------------------------------------------------------------

async def scenario(ctx: Ctx, theme: str, out: Path, exploration: str,
                   model: str | None = None) -> str:
    reply = await ctx.ask(
        f"{theme}/scenario",
        ctx.prompt("scenario", theme=theme.capitalize(), transcript=exploration,
                   total=ctx.cfg.exploration_loops),
        model=model, effort="scenario")
    if not reply.text.lstrip().startswith("#"):
        raise StepFailed(f"{theme}: the scenario did not start with a title")
    write(out / "scenario.md", reply.text)
    return reply.text


# --- bets --------------------------------------------------------------------

async def bets(ctx: Ctx, theme: str, out: Path, scenario_text: str) -> list[str]:
    """Turn a scenario into claims that reality can confirm or falsify.

    This is where imagination meets the ledger. Runs one theme at a time so
    each theme sees the bets the previous one just logged.
    """
    book = L.load(ctx.cfg.ledger_dir / f"{theme}.md")
    memo = (ctx.cfg.ledger_dir / "CALIBRATION.md").read_text(encoding="utf-8")
    wanted = ctx.cfg.bets_per_theme
    data = await ctx.ask_checked(
        f"{theme}/bets",
        ctx.prompt("bets", theme=theme.capitalize(), n=wanted, scenario=scenario_text,
                   calibration=active_heuristics(memo),
                   open_claims=L.open_claims_digest(ctx.cfg.ledger_dir) or "- none"),
        BETS_SCHEMA, lambda d: L.validate_bets(d.get("bets", []), ctx.run_date, wanted),
        role="research", web=True)
    origin = f"scenario {out.relative_to(ctx.cfg.root).as_posix()}/scenario.md"
    ids = L.append_claims(book, theme, data["bets"], ctx.run_date, origin)
    L.save(book)
    lines = [f"# Bets: {theme}, {ctx.run_date}", ""]
    for cid, bet in zip(ids, data["bets"]):
        lines += [f"## {cid}", "", bet["claim"], "",
                  f"- Resolve by: {bet['resolve_by']}" + (" (pre-announced)" if bet["pre_announced"] else ""),
                  f"- Tests: {bet['tests']}",
                  f"- Today: {bet['baseline']} {L.source_tag(bet['baseline_url'], bet['baseline_date'])}",
                  ""]
    write_json(out / "bets.json", {"ids": ids, **data})
    write(out / "bets.md", "\n".join(lines))
    return ids


def active_heuristics(memo: str) -> str:
    """Only the active section of the calibration memo, heuristic lines only.

    The memo's evidence trails are long. The bets step needs the lessons,
    not the case files.
    """
    section = memo.split("## Active heuristics", 1)[-1].split("\n## ", 1)[0]
    keep = [ln for ln in section.splitlines() if ln.startswith(("### ", "- Heuristic:"))]
    return "\n".join(keep).replace("- Heuristic: ", "") or "No active heuristics."
