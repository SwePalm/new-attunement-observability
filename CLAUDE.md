# Attunement Observatory

Method v3. The observatory is a Python program (`observatory/`) that calls
models through the Claude Agent SDK with an API key from `.env`. It is not a
set of instructions for you to act out. `README.md` explains the method.

In a session here, use the `observatory` skill to run, continue and review
runs, and the `instrument-review` skill for changes to the method.

## Invariants

- **Evidence flows downstream only.** `question`, `explore-*` and `scenario`
  prompts must never be given ledger content, grades or the calibration memo.
  `tests/test_pipeline.py::test_imagination_never_sees_the_ledger` holds this.
- **The ledger is append-only and written only by `observatory/ledger.py`.**
  Never edit `ledger/*.md` by hand. A wrong grade is corrected by a later one.
- **The instrument is frozen between versions.** `prompts/`, `observatory/`
  and the cohorts change only through a proposal the maintainer merges, with a
  bump of `METHOD_VERSION` in `observatory/__init__.py`.
- **Do not do the pipeline's work by hand.** Grading a claim or writing a
  scenario in conversation bypasses the budget, the checks and the version.
- **No em-dashes in any artifact.** Enforced in code (`backend.clean`); keep
  it out of anything you write here too.
- The 22 themes are fixed and carry history from v1. Do not rename, merge or
  split them.

## Working on the code

```bash
python -m pytest          # must pass before any commit that touches observatory/ or prompts/
python -m observatory doctor
```

Tests run the whole pipeline against a scripted model and cost nothing. The
maintainer is not a developer by trade: explain new functions in their
docstrings, prefer plain code to clever code, and write out git commands in
full when a git step is needed.

`output/2026-02` to `output/cycle-2026-09` are v1 and v2 history. Leave them.
