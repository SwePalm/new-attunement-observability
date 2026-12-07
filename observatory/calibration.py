"""The calibration memo: what the pipeline has learned about its own mistakes.

The model proposes changes as data (reconfirm, add, retire, watch). This
module applies them, and is where the memo's hard bounds are enforced: at
most ten active heuristics, at least two real claim ids behind each new one,
and automatic retirement when a heuristic passes its expiry month without
being reconfirmed. A model cannot talk its way past a bound that lives in
code.
"""

from __future__ import annotations

import re
from pathlib import Path

MAX_ACTIVE = 10
EXTEND_MONTHS = 3
ACTIVE, WATCH, RETIRED = "## Active heuristics", "## Watch list", "## Retired heuristics"

SCHEMA = {
    "type": "object",
    "properties": {
        "reconfirm": {"type": "array", "items": {
            "type": "object",
            "properties": {"id": {"type": "string"}, "note": {"type": "string"}},
            "required": ["id", "note"]}},
        "add": {"type": "array", "items": {
            "type": "object",
            "properties": {"heuristic": {"type": "string"},
                           "evidence": {"type": "string",
                                        "description": "claim ids with their grades, in one line"},
                           "claim_ids": {"type": "array", "items": {"type": "string"}}},
            "required": ["heuristic", "evidence", "claim_ids"]}},
        "retire": {"type": "array", "items": {
            "type": "object",
            "properties": {"id": {"type": "string"}, "reason": {"type": "string"}},
            "required": ["id", "reason"]}},
        "watch": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["reconfirm", "add", "retire", "watch"],
}


def add_months(month: str, n: int) -> str:
    y, m = map(int, month.split("-"))
    total = y * 12 + (m - 1) + n
    return f"{total // 12}-{total % 12 + 1:02d}"


def _split(text: str) -> tuple[list[str], dict[str, list[str]], list[str], list[str]]:
    """Memo -> (preamble, {CAL-id: block lines}, watch lines, retired lines)."""
    lines = text.split("\n")

    def at(prefix: str) -> int:
        for i, ln in enumerate(lines):
            if ln.startswith(prefix):
                return i
        raise ValueError(f"CALIBRATION.md: missing section '{prefix}'")

    a, w, r = at(ACTIVE), at(WATCH), at(RETIRED)
    blocks: dict[str, list[str]] = {}
    current = None
    for ln in lines[a + 1:w]:
        if ln.startswith("### "):
            current = ln[4:].strip()
            blocks[current] = [ln]
        elif current:
            blocks[current].append(ln)
    for block in blocks.values():
        while block and not block[-1].strip():
            block.pop()
    return lines[:a + 1], blocks, lines[w:r], lines[r:]


def _expiry(block: list[str]) -> str:
    for ln in block:
        m = re.match(r"- Expires: (\d{4}-\d{2})", ln)
        if m:
            return m.group(1)
    return ""


def _set_expiry(block: list[str], month: str) -> None:
    for i, ln in enumerate(block):
        if ln.startswith("- Expires:"):
            block[i] = f"- Expires: {month} (extend +{EXTEND_MONTHS} months on re-confirmation)"


def apply(memo_path: Path, actions: dict, run_date: str, known_claims: set[str]) -> list[str]:
    """Apply proposed changes within the bounds. Returns a plain-language log."""
    month = run_date[:7]
    head, blocks, watch, retired = _split(memo_path.read_text(encoding="utf-8"))
    log: list[str] = []
    retiring: list[tuple[str, str]] = []

    touched = set()
    for item in actions.get("reconfirm", []):
        block = blocks.get(item["id"])
        if not block:
            log.append(f"ignored reconfirm of unknown {item['id']}")
            continue
        spot = next(i for i, ln in enumerate(block) if ln.startswith("- Expires:"))
        block.insert(spot, f"- Re-confirmed: {run_date}. {' '.join(item['note'].split())}")
        _set_expiry(block, max(_expiry(block), add_months(month, EXTEND_MONTHS)))
        touched.add(item["id"])
        log.append(f"reconfirmed {item['id']}, now expires {_expiry(block)}")

    for item in actions.get("retire", []):
        if item["id"] in blocks and item["id"] not in touched:
            retiring.append((item["id"], " ".join(item["reason"].split())))
    for cid, block in blocks.items():
        if cid not in touched and _expiry(block) and _expiry(block) < month \
                and cid not in [r[0] for r in retiring]:
            retiring.append((cid, f"expired {_expiry(block)} without re-confirmation"))

    retired_blocks: list[str] = []
    for cid, reason in retiring:
        block = blocks.pop(cid)
        retired_blocks += block + [f"- Retired: {run_date}, {reason}", ""]
        log.append(f"retired {cid}: {reason}")

    numbers = [int(m.group(1)) for m in re.finditer(r"### CAL-(\d+)", memo_path.read_text(encoding="utf-8"))]
    next_number = max(numbers, default=0) + 1
    for item in actions.get("add", []):
        real = [c for c in item.get("claim_ids", []) if c in known_claims]
        if len(set(real)) < 2:
            watch_line = f"- {' '.join(item['heuristic'].split())} (proposed {run_date}, fewer than two verifiable claim ids)"
            watch = _append_bullet(watch, watch_line)
            log.append("moved a proposed heuristic to the watch list: fewer than two real claim ids")
            continue
        if len(blocks) >= MAX_ACTIVE:
            watch = _append_bullet(watch, f"- {' '.join(item['heuristic'].split())} "
                                          f"(proposed {run_date}, memo full: {', '.join(real)})")
            log.append("moved a proposed heuristic to the watch list: the memo is full")
            continue
        cid = f"CAL-{next_number:03d}"
        next_number += 1
        blocks[cid] = [
            f"### {cid}",
            f"- Heuristic: {' '.join(item['heuristic'].split())}",
            f"- Evidence: {' '.join(item['evidence'].split())}",
            f"- Logged: {month}",
            f"- Expires: {add_months(month, EXTEND_MONTHS)} (extend +{EXTEND_MONTHS} months on re-confirmation)",
        ]
        log.append(f"added {cid}")

    for text in actions.get("watch", []):
        watch = _append_bullet(watch, f"- {' '.join(text.split())} (noted {run_date})")
        log.append("added a watch-list note")

    if retired_blocks:
        retired = [ln for ln in retired if ln.strip() != "None."]
        while retired and not retired[-1].strip():
            retired.pop()
        retired += [""] + retired_blocks

    out = head + [""]
    for block in blocks.values():
        out += block + [""]
    out += watch + retired
    memo_path.write_text("\n".join(out).rstrip("\n") + "\n", encoding="utf-8")
    return log or ["no changes"]


def _append_bullet(section: list[str], bullet: str) -> list[str]:
    section = list(section)
    while section and not section[-1].strip():
        section.pop()
    return section + [bullet, ""]
