---
name: instrument-review
description: Review the observatory's method itself and propose changes to its prompts or rules. Use when the user asks for an instrument review or a method review, wants to change a prompt, or at the end of a cycle when the calibration memo keeps pointing at the same step. Proposes; never applies.
---

# Instrument review

The observatory learns at three speeds, and they are kept apart on purpose:

- the ledger changes every run, automatically;
- the calibration memo changes at every cycle close, within bounds enforced
  in `observatory/calibration.py`;
- the instrument (the files in `prompts/`, the code in `observatory/`, the
  cohorts) changes only here, rarely, and only when the user merges it.

The reason is comparability. A scorecard means something only next to other
scorecards produced the same way. If prompts drift a little every run, the
observatory can no longer tell a change in the world from a change in itself.

## What to read

- `ledger/CALIBRATION.md`, active and retired heuristics and the watch list
- the last cycles' `output/cycle-*/delta-report.md` and `calibration.md`
- `RUN.md` of the runs in between, especially anything blocked
- a sample of `exploration.md` and `scenario.md` files across themes. Look
  for the pipeline's attractors: lenses that recur, scenarios that resolve to
  the same scarce thing or the same closing move, questions that restate
  last cycle's.
- the current `prompts/`

## What to produce

One file, `proposals/YYYY-MM-instrument-review.md`, with at most five
proposed changes. For each:

- the file and the exact text, as a before and after block;
- the evidence: calibration heuristic ids, claim ids, or named run artifacts.
  A change without at least two concrete instances behind it is not ready;
- what should measurably improve, and how a later review would tell;
- what the change might bias. Every instruction added to an imagination
  prompt (`question`, `explore-*`, `scenario`) narrows what the model can
  imagine, so the bar there is highest. Removing guidance is usually the
  better fix than adding it.

End with a recommendation: merge all, some or none. "None" is a normal
outcome.

Do not edit `prompts/` or `observatory/` in the same piece of work. If the
user merges a proposal, the change is then made on a branch together with a
bump of `METHOD_VERSION` in `observatory/__init__.py`, and the proposal file
gets a line saying that scorecards before and after are not comparable.
