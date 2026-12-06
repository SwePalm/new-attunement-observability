"""The signals ledger: the observatory's memory, and the one thing that must
never be damaged.

In method v2 the model edited these files itself, and every run needed a
manual diff check to prove nothing had been rewritten. Here the model only
proposes grades and claims as data; this module is the only code that
touches a ledger file, and it can only do three things: append a grade line,
update a Status line, and move a finished claim block to "Resolved claims".
Claim text and earlier grades are copied through byte for byte.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

GRADES = ("open", "confirmed", "decayed", "falsified", "expired")
OPEN_HEADER = "## Open claims"
RESOLVED_HEADER = "## Resolved claims"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

_FIELD = re.compile(r"^- (Claim|Horizon|Source|Status|Origin|Baseline):\s*(.*)$")
_RESOLVE_BY = re.compile(r"logged (\d{4}-\d{2}), resolve by (\d{4}-\d{2})")
_GRADE_LINE = re.compile(r"^(\s+)- (\d{4}-\d{2}(?:-\d{2})?): ")


@dataclass
class Claim:
    """One claim block, kept as its original lines plus the parsed fields."""

    id: str
    lines: list[str]
    fields: dict[str, str] = field(default_factory=dict)

    @property
    def text(self) -> str:
        return self.fields.get("Claim", "")

    @property
    def status(self) -> str:
        return self.fields.get("Status", "open")

    @property
    def logged(self) -> str:
        m = _RESOLVE_BY.search(self.fields.get("Horizon", ""))
        return m.group(1) if m else ""

    @property
    def resolve_by(self) -> str:
        m = _RESOLVE_BY.search(self.fields.get("Horizon", ""))
        return m.group(2) if m else ""

    @property
    def is_seed(self) -> bool:
        """Method-v1 seed claims were retired in 2026-08 and are not graded."""
        return "seeded from pre-ledger" in self.fields.get("Source", "")

    @property
    def grade_lines(self) -> list[str]:
        return [ln.strip() for ln in self.lines if _GRADE_LINE.match(ln)]

    def graded_on(self, run_date: str) -> bool:
        return any(g.startswith(f"- {run_date}:") for g in self.grade_lines)


@dataclass
class Ledger:
    """A ledger file split into the parts this module is allowed to move."""

    path: Path
    head: list[str]        # everything up to and including "## Open claims"
    open: list[Claim]
    middle: list[str]      # the "## Resolved claims" header and its blank lines
    resolved: list[Claim]

    def render(self) -> str:
        out = list(self.head)
        for claim in self.open:
            out += claim.lines
        out += self.middle
        for claim in self.resolved:
            out += claim.lines
        return "\n".join(out)

    def find(self, claim_id: str) -> Claim | None:
        for claim in self.open + self.resolved:
            if claim.id == claim_id:
                return claim
        return None

    @property
    def live(self) -> list[Claim]:
        """Open claims a grading run should look at."""
        return [c for c in self.open if not c.is_seed]


def _blocks(lines: list[str]) -> tuple[list[str], list[Claim]]:
    """Split section lines into (lines before the first claim, claim blocks)."""
    intro: list[str] = []
    claims: list[Claim] = []
    for line in lines:
        if line.startswith("### "):
            claims.append(Claim(id=line[4:].strip(), lines=[line]))
        elif claims:
            claims[-1].lines.append(line)
            m = _FIELD.match(line)
            if m:
                claims[-1].fields[m.group(1)] = m.group(2).strip()
        else:
            intro.append(line)
    return intro, claims


def load(path: Path) -> Ledger:
    lines = path.read_text(encoding="utf-8").split("\n")
    try:
        i_open = lines.index(OPEN_HEADER)
        i_res = lines.index(RESOLVED_HEADER)
    except ValueError as exc:
        raise ValueError(f"{path.name}: missing '{OPEN_HEADER}' or '{RESOLVED_HEADER}'") from exc
    open_intro, open_claims = _blocks(lines[i_open + 1:i_res])
    res_intro, res_claims = _blocks(lines[i_res + 1:])
    return Ledger(
        path=path,
        head=lines[:i_open + 1] + open_intro,
        open=open_claims,
        middle=[RESOLVED_HEADER] + res_intro,
        resolved=res_claims,
    )


def _tidy(claim: Claim) -> None:
    """Make a block end with exactly one blank line, so moved blocks stay apart."""
    while claim.lines and claim.lines[-1].strip() == "":
        claim.lines.pop()
    claim.lines.append("")


def save(ledger: Ledger) -> None:
    for claim in ledger.open + ledger.resolved:
        _tidy(claim)
    if not ledger.middle or ledger.middle[-1].strip() != "":
        ledger.middle.append("")
    ledger.path.write_text(ledger.render().rstrip("\n") + "\n", encoding="utf-8")


def source_tag(url: str, when: str) -> str:
    return f"(source: {url}, {when})"


def month_label(d: date) -> str:
    return f"{MONTHS[d.month - 1]} {d.year}"


def validate_grades(expected_ids: set[str], grades: list[dict]) -> list[str]:
    """Return what is wrong with a set of proposed grades, in plain words.

    The list goes back to the model for one correction round, so every
    message says what to fix.
    """
    problems = []
    live_ids = set(expected_ids)
    seen: set[str] = set()
    for g in grades:
        cid = g.get("id", "")
        if cid not in live_ids:
            problems.append(f"{cid}: not one of the claims you were asked to grade")
            continue
        if cid in seen:
            problems.append(f"{cid}: graded more than once")
        seen.add(cid)
        grade = g.get("grade")
        if grade not in GRADES:
            problems.append(f"{cid}: grade '{grade}' is not one of {', '.join(GRADES)}")
        elif grade != "open" and not (g.get("source_url", "").startswith("http") and g.get("source_date")):
            problems.append(f"{cid}: a '{grade}' grade needs source_url and source_date")
        if not g.get("note", "").strip():
            problems.append(f"{cid}: empty note")
    for cid in sorted(live_ids - seen):
        problems.append(f"{cid}: no grade given; every live claim gets exactly one")
    return problems


def apply_grades(ledger: Ledger, grades: list[dict], run_date: str) -> dict[str, int]:
    """Write validated grades into the ledger. Safe to call twice for one date."""
    tally = {g: 0 for g in GRADES}
    for g in grades:
        claim = ledger.find(g["id"])
        if claim is None or claim not in ledger.open or claim.graded_on(run_date):
            continue
        _tidy(claim)
        indent = " "
        for ln in claim.lines:
            m = _GRADE_LINE.match(ln)
            if m:
                indent = m.group(1)
        line = f"{indent}- {run_date}: {g['grade']}, {one_line(g['note'])}"
        if g.get("source_url"):
            line += " " + source_tag(g["source_url"], g.get("source_date", ""))
        claim.lines.insert(len(claim.lines) - 1, line)
        tally[g["grade"]] += 1
        if g["grade"] != "open":
            for i, ln in enumerate(claim.lines):
                if ln.startswith("- Status:"):
                    claim.lines[i] = f"- Status: {g['grade']}"
            claim.fields["Status"] = g["grade"]
            ledger.open.remove(claim)
            ledger.resolved.append(claim)
    return tally


def one_line(text: str) -> str:
    return " ".join(text.split())


def next_id(ledger: Ledger, theme: str, month: str) -> str:
    prefix = f"{theme}-{month}-"
    used = [int(c.id[len(prefix):]) for c in ledger.open + ledger.resolved
            if c.id.startswith(prefix) and c.id[len(prefix):].isdigit()]
    return f"{prefix}{max(used, default=0) + 1:02d}"


def append_claims(ledger: Ledger, theme: str, bets: list[dict], run_date: str,
                  origin: str) -> list[str]:
    """Add new open claims. Returns the ids that were created."""
    month = run_date[:7]
    known = {one_line(c.text) for c in ledger.open + ledger.resolved}
    created = []
    for bet in bets:
        text = one_line(bet["claim"])
        if text in known:        # the run was resumed after this bet was written
            continue
        cid = next_id(ledger, theme, month)
        span = _months_between(month, bet["resolve_by"])
        horizon = "0–12 months" if span <= 12 else "12–36 months"
        lines = [
            f"### {cid}",
            f"- Claim: {text}",
            f"- Horizon: {horizon} (logged {month}, resolve by {bet['resolve_by']})",
            f"- Source: {bet['baseline_url']}, {bet['baseline_date']}",
            f"- Origin: {origin}" + (", pre-announced" if bet.get("pre_announced") else ""),
            f"- Baseline: as of {run_date}, {one_line(bet['baseline'])}",
            "- Status: open",
            "- Grades:",
            "",
        ]
        fields = {"Claim": text, "Status": "open",
                  "Horizon": f"{horizon} (logged {month}, resolve by {bet['resolve_by']})",
                  "Source": f"{bet['baseline_url']}, {bet['baseline_date']}"}
        ledger.open.append(Claim(id=cid, lines=lines, fields=fields))
        known.add(text)
        created.append(cid)
    return created


def _months_between(start: str, end: str) -> int:
    y1, m1 = map(int, start.split("-"))
    y2, m2 = map(int, end.split("-"))
    return (y2 - y1) * 12 + (m2 - m1)


def validate_bets(bets: list[dict], run_date: str, wanted: int) -> list[str]:
    problems = []
    if len(bets) != wanted:
        problems.append(f"expected exactly {wanted} bets, got {len(bets)}")
    month = run_date[:7]
    for i, bet in enumerate(bets, 1):
        tag = f"bet {i}"
        for key in ("claim", "resolve_by", "baseline", "baseline_url", "baseline_date", "tests"):
            if not str(bet.get(key, "")).strip():
                problems.append(f"{tag}: '{key}' is empty")
        rb = str(bet.get("resolve_by", ""))
        if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", rb):
            problems.append(f"{tag}: resolve_by must be YYYY-MM")
        elif not 1 <= _months_between(month, rb) <= 36:
            problems.append(f"{tag}: resolve_by must be 1 to 36 months after {month}")
        if not str(bet.get("baseline_url", "")).startswith("http"):
            problems.append(f"{tag}: baseline_url must be a link you opened")
    if bets and not any(
        re.fullmatch(r"\d{4}-\d{2}", str(b.get("resolve_by", "")))
        and _months_between(month, b["resolve_by"]) <= 4 for b in bets
    ):
        problems.append("at least one bet must resolve within 4 months, so the next "
                        "few grading runs have something that can move")
    return problems


def open_claims_digest(ledger_dir: Path) -> str:
    """Every live open claim in every theme, one line each.

    Given to the bets step so it does not log a second claim that the same
    real-world event would resolve (calibration heuristic CAL-008).
    """
    rows = []
    for path in sorted(ledger_dir.glob("*.md")):
        if path.stem in ("README", "CALIBRATION"):
            continue
        for claim in load(path).live:
            rows.append(f"- {claim.id} (by {claim.resolve_by}): {claim.text}")
    return "\n".join(rows)
