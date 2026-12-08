# Attunement Observatory

A weekly foresight loop across 22 Human-AI themes. Each week a frontier model
is asked to look at one group of themes, find the question each one needs
asked now, explore it in five loops of question and answer, and imagine the
world that exploration points to. Then the observatory holds the model to it:
every scenario is turned into dated, falsifiable bets, and every later run
starts by grading earlier bets against what actually happened.

It is not a prediction engine. It is an instrument for listening to how a
model imagines the near future, with a public score of how those imaginings
fare.

## How it works (method v3)

```text
every week, for one cohort of 5 or 6 themes

  grade      check the theme's open claims against reality    web research
  question   find the question the theme needs asked now      web research
  explore    an answer, then five loops: a new lens, a        pure imagination
             non-obvious question, an unrestrained answer
  scenario   one lived world, within ten years                pure imagination
  bets       three dated claims that test the scenario        web research

every four weeks, when all 22 themes are fresh

  calibration   what the grades say about the pipeline's own biases
  delta report  the receipts
  frameworks    several models each map the 22 scenarios into five waves
  meta          where those models agree, diverge and drift
  outlook       the essay
```

Two rules shape everything:

**Evidence flows downstream only.** The question, the exploration and the
scenario see the theme and one short paragraph of standpoint
(`prompts/lens.md`). They never see the ledger, earlier grades or the
calibration memo. Accountability is attached after the imagining, as bets.
The model's picture of the future stays its own, and the ledger scores it.

**Code owns what must be exact; the model owns what needs judgment.** The
schedule, the budget, the ledger and the house style live in Python
(`observatory/`). What the model is asked lives in thirteen short prompts
(`prompts/`). The model never edits the ledger: it proposes grades and bets
as data, and code that can only append writes them.

## Setup (once)

You need Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m observatory doctor        # creates .env; open it and paste your API key
python -m observatory doctor --live # checks the key with one tiny paid call
```

`doctor --live` costs about a cent and tells you the key works and which
credential was used. The key in `.env` is a Claude Platform
key, so runs draw on API credits and never on a Claude subscription. `.env`
is ignored by git.

## Every week

```bash
./automation/weekly.sh
```

This starts (or continues) the run on its own branch, commits, pushes and
opens a pull request. Review the pull request, merge it, done. The pieces,
if you want to run them yourself:

```bash
python -m observatory status          # where things stand, whose turn it is
python -m observatory run --dry-run   # the plan, spending nothing
python -m observatory run             # do it, or continue where it stopped
```

A run pauses cleanly when it reaches `per_run_usd` in `observatory.toml`, or
when a step fails. Starting it again does only what is missing. If it paused
on the budget, continue with a higher cap: `./automation/weekly.sh --budget 40`.

## Every four weeks

```bash
./automation/close.sh
```

Runs `python -m observatory close` on its own branch and opens a pull
request. It writes `output/cycle-<date>/`: calibration, delta report, one
framework per model in `[framework] models`, the meta-analysis, and the
outlook. Start reading with `outlook.md`.

## Comparing models

Two ways, both holding the input constant so the difference is the model.

- **Frameworks.** At every close, each model in `[framework] models` builds a
  five-wave framework from the same 22 scenarios. `meta.md` compares them and
  tracks drift against the previous cycle.
- **Lanes.** `python -m observatory lane --model <id>` lets another model run
  the exploration and scenario for the same questions. Results sit beside the
  main ones in `<run>/<theme>/lanes/<model>/`. Lanes never touch the ledger.
  Model ids starting with `openrouter/` go through OpenRouter and need
  `OPENROUTER_API_KEY` in `.env`.

## Where things are

| Path | What it is |
|---|---|
| `observatory.toml` | models, budgets, cohorts: everything you tune |
| `prompts/` | what the model is asked. This is the method |
| `observatory/` | the program. Start with `steps.py` |
| `ledger/` | the claims and their grades, append-only. The asset |
| `output/<date>/` | one weekly run. Start with `RUN.md` |
| `output/cycle-<date>/` | one cycle close |
| `proposals/` | the record of every change to the method |
| `tests/` | `python -m pytest`: the whole pipeline against a scripted model |

## Changing the method

Scorecards are only comparable within one `METHOD_VERSION`
(`observatory/__init__.py`). A change to a prompt, the cohorts or the code
that shapes output goes through `proposals/` and bumps the version. The
calibration memo is how the pipeline learns between versions without anyone
touching a prompt.

## History

- v1 (2025-11 to 2026-02): notebooks, many models, five-wave frameworks.
  [ai-attunement-observability](https://github.com/SwePalm/ai-attunement-observability)
- v2 (2026-07 to 2026-10): Claude Code skills, the ledger, calibration.
  Last v2 commit: `b365210`. Its output folders are kept as they were.
- v3 (2026-12): this. See `proposals/2026-12-method-v3.md` for what changed
  and why.
