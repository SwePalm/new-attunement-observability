---
name: observatory
description: Operate and review the Attunement Observatory in this repo. Use when the user wants to run the weekly observatory run, continue or fix a paused or blocked run, review what a run produced, close a cycle, compare models with a lane, or asks where the observatory stands.
---

# Operating the observatory

The observatory is a Python program, not a set of instructions for you to act
out. Your job in a session is to run it, read what it produced with the
user, and help them judge it. You do not do the pipeline's work by hand: if
you grade a claim or write a scenario yourself, it bypasses the budget, the
ledger checks and the method version, and the run stops being comparable
with any other.

## Commands

Run everything from the repo root.

```bash
python -m observatory doctor          # is the setup sound? add --live for one tiny paid call
python -m observatory status          # runs so far, themes covered, whose turn it is
python -m observatory run --dry-run   # what the next run would do, spending nothing
python -m observatory run             # do this week's run, or continue an unfinished one
python -m observatory close           # after four weekly runs: calibration, delta, frameworks, outlook
python -m observatory lane --model <id>   # another model explores the same questions
```

`automation/weekly.sh` wraps `run`, and `automation/close.sh` wraps `close`,
with the git steps (branch, commit, push, pull request), which the user
prefers not to type by hand. Use the scripts unless there is a reason not to.

## When a run pauses

Read `output/<date>/RUN.md` first; it says what is done, what is blocked and
why. Then:

- Budget reached: the user decides whether to raise `per_run_usd` in
  `observatory.toml`. Do not raise it for them.
- A blocked step: `python -m observatory run` retries only what is missing.
  If the same step fails twice with the same reason, show the user the
  reason instead of retrying again.
- Never delete a step's output to force a redo without asking: for grading
  and bets the ledger has already been written, and the files in the run
  folder are the record of why.

## Reviewing a run with the user

The user reviews by pull request. What deserves their attention, in order:

1. `RUN.md`: scorecard and anything blocked.
2. The `exploration.md` files. This is the part of the method the user cares
   about most. Read them as a critical reader: did the five lenses differ in
   kind, did the questions avoid the obvious, did the answers go somewhere
   the opening did not?
3. The `git diff` of `ledger/`. It should contain only added grade lines,
   Status changes, claim blocks moved intact to "Resolved claims", and new
   claim blocks. Anything else is a bug in `observatory/ledger.py`; say so.
4. The new bets: is each one something a later run can grade without a
   judgment call?

## What you must not change

`prompts/`, `observatory/` and the cohorts in `observatory.toml` are the
instrument. Scorecards are only comparable within one `METHOD_VERSION`, so
they change through a proposal the user merges (see the `instrument-review`
skill), never in passing during a run or a review. If the user asks for a
change to the method in conversation, make it on a branch, bump
`METHOD_VERSION` in `observatory/__init__.py`, and record it in `proposals/`.

The ledger is append-only. Never edit `ledger/*.md` by hand, including to fix
a grade you believe is wrong: a wrong grade is corrected by a later grade.
