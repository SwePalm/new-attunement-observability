"""End-to-end runs against the scripted model: the method, without the bill."""

import asyncio
import json

from observatory import calibration, ledger as L
from observatory.backend import clean
from observatory.close import close, lane
from observatory.run import CHAIN, execute, plan

THEMES = ["labor", "trust"]


def run(cfg, fake, **kw):
    state = plan(cfg, themes=kw.pop("themes", THEMES), run_date=kw.pop("date", "2031-03-03"))
    return asyncio.run(execute(cfg, fake, state, log=lambda *_: None))


def test_a_full_run_produces_every_artifact(cfg, fake):
    live_before = {t: len(L.load(cfg.ledger_dir / f"{t}.md").live) for t in THEMES}
    state = run(cfg, fake)
    assert state["status"] == "complete" and not state["blocked"]
    for theme in THEMES:
        folder = cfg.output_dir / "2031-03-03" / theme
        assert all((folder / f).exists() for f in CHAIN)
        book = L.load(cfg.ledger_dir / f"{theme}.md")
        # one claim resolved, three new bets logged
        assert len(book.live) == live_before[theme] - 1 + cfg.bets_per_theme
        text = (folder / "exploration.md").read_text()
        assert text.count("## Loop ") == 5 and "lens number 5" in text
    assert "—" not in "".join(p.read_text() for p in (cfg.output_dir / "2031-03-03").rglob("*.md"))
    kinds = [c[0] for c in fake.calls]
    assert kinds.count("ask") == 10 and kinds.count("answer") == 10 and kinds.count("open") == 2
    assert abs(state["spent_usd"] - 0.10 * len(fake.calls)) < 1e-6


def test_imagination_never_sees_the_ledger(cfg, fake):
    """Evidence flows downstream only. This is the design rule, as a test."""
    run(cfg, fake)
    for kind, _model, web, prompt in fake.calls:
        if kind in ("question", "open", "ask", "answer", "scenario"):
            assert "CAL-0" not in prompt and "Claim:" not in prompt and "resolve by" not in prompt, kind
        assert web == (kind in ("grade", "question", "bets")), kind


def test_models_follow_their_roles(cfg, fake):
    run(cfg, fake)
    for kind, model, _web, _prompt in fake.calls:
        wanted = cfg.models["research"] if kind in ("grade", "bets") else cfg.models["imagine"]
        assert model == wanted, kind


def test_effort_and_length_are_settings_and_every_call_is_logged(cfg, fake):
    state = run(cfg, fake, themes=["labor"])
    assert fake.efforts["ask"] == {"low"} and fake.efforts["answer"] == {"medium"}
    assert fake.efforts["scenario"] == {"high"} and fake.efforts["grade"] == {None}
    answer_prompt = next(c[3] for c in fake.calls if c[0] == "answer")
    assert "about 700 words" in answer_prompt
    assert len(state["calls"]) == len(fake.calls) and state["calls"][0]["output"] == 500
    assert "Where the money went" in (cfg.output_dir / "2031-03-03" / "RUN.md").read_text()


def test_running_again_does_nothing(cfg, fake):
    run(cfg, fake)
    calls, ledger = len(fake.calls), (cfg.ledger_dir / "labor.md").read_text()
    state = run(cfg, fake)
    assert len(fake.calls) == calls and state["status"] == "complete"
    assert (cfg.ledger_dir / "labor.md").read_text() == ledger


def test_a_failed_step_blocks_one_theme_and_resumes(cfg, fake):
    fake.fail_on = "lens number 2"          # labor or trust fails while answering loop 2
    state = run(cfg, fake)
    assert state["status"] == "paused" and len(state["blocked"]) == 1
    blocked_theme = next(iter(state["blocked"])).split("/")[0]
    other = next(t for t in THEMES if t != blocked_theme)
    assert (cfg.output_dir / "2031-03-03" / other / "bets.md").exists()
    saved = json.loads((cfg.output_dir / "2031-03-03" / blocked_theme / "exploration.json").read_text())
    assert len(saved["loops"]) == 2 and "answer" not in saved["loops"][1]

    before = len(fake.calls)
    state = asyncio.run(execute(cfg, fake, plan(cfg), log=lambda *_: None))   # plain "run" resumes
    assert state["status"] == "complete" and not state["blocked"]
    kinds = [c[0] for c in fake.calls[before:]]
    assert kinds.count("ask") == 3 and kinds.count("answer") == 4 and "grade" not in kinds


def test_the_budget_stops_the_run_cleanly(cfg, fake):
    fake.cost = 5.0                          # 25 dollar budget: five calls
    state = run(cfg, fake)
    assert state["status"] == "paused" and 25.0 <= state["spent_usd"] <= 35.0
    assert len(fake.calls) <= 7


def test_bad_grades_get_one_correction_round(cfg, fake):
    fake.bad_grades_once = True
    state = run(cfg, fake, themes=["labor"])
    assert state["status"] == "complete"
    prompts = [c[3] for c in fake.calls if c[0] == "grade"]
    assert len(prompts) == 2 and "rejected by the ledger" in prompts[1]
    assert "made-up" not in (cfg.ledger_dir / "labor.md").read_text()


def test_cohorts_rotate(cfg, fake):
    first = plan(cfg, run_date="2031-03-03")
    assert first["cohort"] == "rules-and-power"
    asyncio.run(execute(cfg, fake, first, log=lambda *_: None))
    assert plan(cfg, run_date="2031-03-10")["cohort"] == "work-and-markets"


def test_close_and_lane(cfg, fake):
    run(cfg, fake)
    state = asyncio.run(close(cfg, fake, log=lambda *_: None))
    out = cfg.output_dir / f"cycle-{state['close_date']}"
    assert (out / "delta-report.md").exists() and (out / "calibration.md").exists()
    assert not (out / "frameworks").exists() and "skipped" in " ".join(state["notes"])
    assert "Re-confirmed: " + state["close_date"] in (cfg.ledger_dir / "CALIBRATION.md").read_text()

    state = asyncio.run(close(cfg, fake, partial=True, log=lambda *_: None))
    assert state["status"] == "complete"
    assert len(list((out / "frameworks").glob("*.md"))) == 2 and (out / "meta.md").exists()
    assert (out / "outlook.md").exists()
    framework_prompt = next(c[3] for c in fake.calls if c[0] == "framework")
    assert "THEME: Labor" in framework_prompt and "A day in this future" in framework_prompt

    report = asyncio.run(lane(cfg, fake, "openrouter/some/model", log=lambda *_: None))
    assert sorted(report["done"]) == THEMES
    assert (cfg.output_dir / "2031-03-03" / "labor" / "lanes" / "openrouter-some-model" / "scenario.md").exists()
    assert all(c[1] == "openrouter/some/model" for c in fake.calls[-24:])


MEMO = """# Calibration memo

## Active heuristics

### CAL-001
- Heuristic: First bias.
- Evidence: a-1 (falsified), a-2 (falsified)
- Logged: 2030-10
- Expires: 2031-06 (extend +3 months on re-confirmation)

### CAL-002
- Heuristic: Second bias, about to lapse.
- Evidence: a-1 (confirmed), a-2 (confirmed)
- Logged: 2030-10
- Expires: 2031-01 (extend +3 months on re-confirmation)

### CAL-003
- Heuristic: Third bias.
- Evidence: a-1 (confirmed), a-2 (confirmed)
- Logged: 2030-12
- Expires: 2031-04 (extend +3 months on re-confirmation)

## Watch list

- an older note

## Retired heuristics

None.
"""


def test_calibration_bounds_live_in_code(tmp_path):
    memo = tmp_path / "CALIBRATION.md"
    memo.write_text(MEMO)
    known = {"a-1", "a-2"}
    log = calibration.apply(memo, {
        "reconfirm": [{"id": "CAL-003", "note": "again"}, {"id": "CAL-999", "note": "?"}],
        "add": [{"heuristic": "Invented evidence.", "evidence": "x", "claim_ids": ["fake-1", "fake-2"]},
                {"heuristic": "Real evidence.", "evidence": "a-1, a-2", "claim_ids": sorted(known)}],
        "retire": [{"id": "CAL-001", "reason": "no longer true"}],
        "watch": ["a pattern"],
    }, "2031-03-01", known)
    text = memo.read_text()
    joined = " | ".join(log)
    assert "retired CAL-001" in joined and "added CAL-004" in joined and "unknown CAL-999" in joined
    assert "fewer than two real claim ids" in joined
    # CAL-002 expired 2031-01 and was not reconfirmed, so code retires it without being asked
    assert "retired CAL-002: expired 2031-01" in joined
    active = text.split("## Active heuristics")[1].split("## Watch list")[0]
    assert active.count("### CAL-") == 2 and "CAL-001" not in active
    assert "- Expires: 2031-06" in active.split("### CAL-003")[1].split("###")[0]
    assert "None." not in text.split("## Retired heuristics")[1] and "an older note" in text


def test_house_style_is_enforced_by_code():
    assert clean("one — two—three") == "one, two, three"


def test_a_second_run_on_the_same_day_gets_its_own_folder(cfg, fake):
    first = plan(cfg, themes=["labor"])
    asyncio.run(execute(cfg, fake, first, log=lambda *_: None))
    second = plan(cfg, themes=["trust"])
    assert second["run_date"] == first["run_date"] and second["folder"] == first["run_date"] + "-2"
    asyncio.run(execute(cfg, fake, second, log=lambda *_: None))
    assert (cfg.output_dir / second["folder"] / "trust" / "bets.md").exists()
    assert f"- {first['run_date']}:" in (cfg.ledger_dir / "trust.md").read_text()   # true date in the ledger
    from observatory.close import latest_dives
    assert set(latest_dives(cfg)) == {"labor", "trust"}


def test_a_close_that_hit_its_budget_can_continue(cfg, fake):
    from dataclasses import replace
    run(cfg, fake)
    fake.cost = 6.0                                  # 15 dollar cap: three calls
    state = asyncio.run(close(cfg, fake, partial=True, log=lambda *_: None))
    assert state["status"] == "paused" and "--budget" in " ".join(state["notes"])
    out = cfg.output_dir / f"cycle-{state['close_date']}"
    assert not (out / "outlook.md").exists()
    fake.cost = 0.01
    state = asyncio.run(close(replace(cfg, per_close_usd=40.0), fake, partial=True, log=lambda *_: None))
    assert state["status"] == "complete" and (out / "outlook.md").exists() and (out / "meta.md").exists()
