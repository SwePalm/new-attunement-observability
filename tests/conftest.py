"""A scripted stand-in for the model, so the whole pipeline can run for free.

Tests run on a copy of the real ledger, which grows every week. They use run
dates far in the future (2031) so nothing in them depends on what the real
ledger happens to contain today.
"""

import re
import shutil
from pathlib import Path

import pytest

from observatory.backend import Reply, StepFailed
from observatory.config import load_config

REPO = Path(__file__).resolve().parent.parent


class FakeBackend:
    """Answers every prompt with plausible, valid output and records the calls."""

    def __init__(self, cost=0.10):
        self.cost = cost
        self.calls = []            # (kind, model, web, prompt)
        self.efforts = {}          # kind -> efforts it was called with
        self.fail_on = None        # substring of a prompt that should fail once
        self.bad_grades_once = False

    async def ask(self, *, prompt, model, web=False, schema=None, max_usd=None, effort=None):
        kind = self.kind(prompt)
        self.calls.append((kind, model, web, prompt))
        self.efforts.setdefault(kind, set()).add(effort)
        if self.fail_on and self.fail_on in prompt:
            self.fail_on = None
            raise StepFailed("simulated failure", self.cost)
        data, text = None, f"Some thoughtful prose — with a dash. ({kind})"
        if kind == "grade":
            ids = re.findall(r"^([a-z]+-\d{4}-\d{2}-\d{2})$", prompt.split("Claims to grade:")[1], re.M)
            grades = [{"id": i, "grade": "open", "note": "checked the primary source; nothing yet"} for i in ids]
            if ids:
                grades[0] = {"id": ids[0], "grade": "confirmed", "timing": "forward",
                             "note": "it happened — as stated", "source_url": "https://example.org/a",
                             "source_date": "Dec 2026"}
            if self.bad_grades_once and "rejected by the ledger" not in prompt:
                self.bad_grades_once = False
                grades = grades[1:] + [{"id": "made-up-2026-01-01", "grade": "confirmed", "note": "x"}]
            data = {"grades": grades, "events": [], "surprises": []}
        elif kind == "question":
            theme = re.search(r"Theme: (\w+)", prompt).group(1)
            data = {"question": f"What does {theme} cost us now?", "why_now": "Because of the shift.",
                    "shifts": [{"what": "Something changed", "url": "https://example.org/s", "date": "Nov 2026"}]}
        elif kind == "ask":
            n = re.search(r"This is loop (\d+)", prompt).group(1)
            text = f"LENS: lens number {n}\nQUESTION: What about angle {n}?"
        elif kind == "scenario":
            text = "# A World\n\n*What would you keep?*\n\nA day in this future."
        elif kind == "bets":
            n = int(re.search(r"find (\d+) of them", prompt).group(1))
            theme = re.search(r"Theme: (\w+)", prompt).group(1)
            today = re.search(r"Today: (\d{4})-(\d{2})", prompt)
            months = int(today.group(1)) * 12 + int(today.group(2)) - 1      # bets resolve 1-3 months out

            def later(n):
                return f"{(months + n) // 12}-{(months + n) % 12 + 1:02d}"

            data = {"bets": [{"claim": f"Actor {theme} {i} does an observable thing by a date.",
                              "tests": "the core mechanism", "resolve_by": later(i + 1),
                              "baseline": "not yet done", "baseline_url": "https://example.org/b",
                              "baseline_date": "Dec 2026", "pre_announced": False} for i in range(n)]}
        elif kind == "calibrate":
            data = {"reconfirm": [{"id": "CAL-004", "note": "seen again"}], "add": [], "retire": [], "watch": []}
        elif kind in ("framework", "meta", "delta", "outlook"):
            text = f"# A {kind}\n\nBody."
        if schema and data is None:
            raise AssertionError(f"schema requested for unexpected prompt kind {kind}")
        return Reply(text=text, data=data,
                     cost_usd=self.cost, model=model, auth="ANTHROPIC_API_KEY",
                     tokens={"input": 1000, "output": 500, "cache_read": 0, "cache_write": 0})

    @staticmethod
    def kind(prompt):
        markers = [("Claims to grade:", "grade"), ("Find the question this theme", "question"),
                   ("Reply with exactly two lines", "ask"), ("This is the opening of an exploration", "open"),
                   ("You are in the middle of an exploration", "answer"), ("Turn it into a scenario", "scenario"),
                   ("commit to each as a bet", "bets"), ("Decide what the new grades mean", "calibrate"),
                   ("Write the Delta Report", "delta"), ("five waves of change", "framework"),
                   ("Write a meta-analysis", "meta"), ("Write The Outlook", "outlook")]
        for marker, kind in markers:
            if marker in prompt:
                return kind
        raise AssertionError("unrecognised prompt:\n" + prompt[:300])


@pytest.fixture
def cfg(tmp_path):
    """A private copy of the real ledger and prompts, so tests cannot hurt the repo."""
    for name in ("ledger", "prompts"):
        shutil.copytree(REPO / name, tmp_path / name)
    shutil.copy(REPO / "observatory.toml", tmp_path / "observatory.toml")
    (tmp_path / ".env").write_text("ANTHROPIC_API_KEY=test-key\n")
    return load_config(tmp_path)


@pytest.fixture
def fake():
    return FakeBackend()
