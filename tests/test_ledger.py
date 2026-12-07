"""The ledger is the asset. These tests are the reason it can be trusted to code."""

from collections import Counter

from observatory import ledger as L
from tests.conftest import REPO


def ledger_files():
    return [p for p in sorted((REPO / "ledger").glob("*.md")) if p.stem not in ("README", "CALIBRATION")]


def test_every_real_ledger_file_reads_and_renders_unchanged():
    files = ledger_files()
    assert len(files) == 22
    for path in files:
        assert L.load(path).render() == path.read_text(encoding="utf-8"), path.name


def test_real_claims_parse_completely():
    total = 0
    for path in ledger_files():
        book = L.load(path)
        for claim in book.open + book.resolved:
            total += 1
            assert claim.text and claim.logged and claim.resolve_by, claim.id
        assert all(c.status == "open" for c in book.open), path.name
        assert all(c.status != "open" for c in book.resolved), path.name
    assert total >= 432      # the count on the day v3 was built; it only grows


def test_grading_only_appends_and_moves(cfg):
    path = cfg.ledger_dir / "labor.md"
    before = path.read_text(encoding="utf-8")
    book = L.load(path)
    live = book.live
    grades = [{"id": c.id, "grade": "open", "note": "nothing new"} for c in live]
    grades[0] = {"id": live[0].id, "grade": "falsified", "note": "the opposite happened",
                 "source_url": "https://example.org/x", "source_date": "Dec 2026"}
    assert L.validate_grades({c.id for c in live}, grades) == []
    tally = L.apply_grades(book, grades, "2026-12-07")
    L.save(book)
    after = path.read_text(encoding="utf-8")

    assert tally["falsified"] == 1 and tally["open"] == len(live) - 1
    # Nothing that was in the file is gone, except one "Status: open" line
    # (now "falsified") and blank lines. Everything else is still there.
    lost = Counter(before.split("\n")) - Counter(after.split("\n"))
    assert set(lost) <= {"", "- Status: open"} and lost["- Status: open"] == 1, lost
    added = list((Counter(after.split("\n")) - Counter(before.split("\n"))).elements())
    # No claim text anywhere changed.
    claims_before = sorted(ln for ln in before.split("\n") if ln.startswith("- Claim:"))
    claims_after = sorted(ln for ln in after.split("\n") if ln.startswith("- Claim:"))
    assert claims_before == claims_after
    assert sum("2026-12-07:" in ln for ln in added) == len(live)

    reloaded = L.load(path)
    assert reloaded.find(live[0].id) in reloaded.resolved
    assert reloaded.find(live[0].id).status == "falsified"


def test_grading_twice_on_one_date_changes_nothing(cfg):
    path = cfg.ledger_dir / "trust.md"
    book = L.load(path)
    grades = [{"id": c.id, "grade": "open", "note": "nothing new"} for c in book.live]
    L.apply_grades(book, grades, "2026-12-07")
    L.save(book)
    once = path.read_text(encoding="utf-8")
    again = L.load(path)
    L.apply_grades(again, grades, "2026-12-07")
    L.save(again)
    assert path.read_text(encoding="utf-8") == once


def test_validation_explains_what_is_wrong():
    ids = {"labor-2026-08-01", "labor-2026-08-02"}
    problems = L.validate_grades(ids, [
        {"id": "labor-2026-08-01", "grade": "confirmed", "note": "yes"},
        {"id": "nope-2026-01-01", "grade": "open", "note": "x"},
    ])
    text = " | ".join(problems)
    assert "needs source_url" in text and "not one of the claims" in text and "labor-2026-08-02: no grade" in text


def test_seed_claims_are_not_live():
    book = L.load(REPO / "ledger" / "labor.md")
    assert any(c.is_seed for c in book.open)
    assert not any(c.is_seed for c in book.live)


def test_new_claims_get_the_next_id_and_survive_a_reload(cfg):
    path = cfg.ledger_dir / "labor.md"
    book = L.load(path)
    bet = {"claim": "Actor does thing by date.", "tests": "t", "resolve_by": "2027-03",
           "baseline": "not yet", "baseline_url": "https://example.org", "baseline_date": "Dec 2026",
           "pre_announced": True}
    assert L.validate_bets([bet], "2026-12-07", 1) == []
    ids = L.append_claims(book, "labor", [bet], "2026-12-07", "scenario output/x/labor/scenario.md")
    L.save(book)
    assert ids == ["labor-2026-12-01"]
    again = L.load(path)
    claim = again.find("labor-2026-12-01")
    assert claim in again.live and claim.resolve_by == "2027-03" and "pre-announced" in claim.fields["Origin"]
    assert L.append_claims(again, "labor", [bet], "2026-12-07", "x") == []   # resumed run: no duplicate


def test_bets_must_be_gradeable():
    bad = {"claim": "Something", "tests": "t", "resolve_by": "soon", "baseline": "b",
           "baseline_url": "see news", "baseline_date": "Dec 2026", "pre_announced": False}
    text = " | ".join(L.validate_bets([bad], "2026-12-07", 3))
    assert "exactly 3" in text and "YYYY-MM" in text and "link you opened" in text
    late = dict(bad, resolve_by="2028-01", baseline_url="https://e.org")
    assert any("within 4 months" in p for p in L.validate_bets([late] * 3, "2026-12-07", 3))
