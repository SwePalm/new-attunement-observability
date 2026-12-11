# Handover: where the observatory stands

Last updated 2026-12-08, after the first complete cycle under method v3.
Read this first in a new conversation or a Claude Code session, then
`README.md` for the method and `proposals/` for why it is the way it is.

## State

- Method v3.1 is on `main` and has run one full cycle: all 22 themes in four
  cohort runs on 2026-12-07 and 2026-12-08, closed as `output/cycle-2026-12-08/`.
- It runs on Stefan's Mac from `~/experiements/new-attunement-observability`,
  with a Python venv in `.venv` and a Claude Platform API key in `.env`. The
  key draws on the $100 monthly API credits of his Max plan. He does not want
  the key on GitHub, so there is no GitHub Actions run.
- Two commands do everything, git steps included:
  `./automation/weekly.sh` for a cohort run, `./automation/close.sh` after
  the fourth. Each ends in a pull request that Stefan merges.

## What the first cycle cost

| | Cost |
|---|---|
| One theme, full chain | $1.30 to $1.70 |
| A cohort run (5 or 6 themes) | $7.50 to $9 |
| Cycle close (two frameworks, meta, outlook, delta, calibration) | $3.26 |
| A whole cycle | about $40 |

The first cycle including three trial runs came to roughly $50. Early trials
cost $4.59 and more per theme because exploration answers ran to 4,000 to
8,000 words; `answer_words = 700` and the `[effort]` settings fixed that.

## Decisions Stefan has made

- Upgrade the existing repo. Rebuild as a program on the Agent SDK with an
  API key. Run on the Mac, review by pull request.
- Minimal bias: theme as the only ground; the model defines the question,
  explores and writes the scenario with as little guidance as possible.
- The exploration (five loops of question and answer) is the heart.
- 22 themes every cycle, as four cohorts. Budget $25 per run.
- Merged v3.1: the grader must search every claim (`proposals/2026-12-grading-depth.md`).

## Decisions made for him that he has not confirmed

He was told about each and did not object, which is not the same as agreeing.

1. Claims are now bets derived from scenarios, not from a news sweep.
2. PESTLE and forces-and-feelings are removed.
3. `prompts/lens.md` was adapted from his v1 context text. He was invited to
   rewrite it in his own words.
4. `answer_words = 700` for exploration answers.

## Open questions

- **The asker's lens repertoire.** Across themes the asker keeps reaching for
  the same families: developmental psychology (8 of 11 themes in the first
  two cohorts), anthropology of gift and debt, political economy,
  phenomenology, theology. Inside one theme the five lenses differ. Stefan
  has not decided whether this is a finding about the model (leave it, and
  compare with a lane) or a defect (show the asker what other themes used).
  The recommendation given was to leave it for the first cycle.
- **Same-family frameworks.** The first meta-analysis says itself that Opus
  and Sonnet agreeing is weak evidence. A non-Claude model in
  `[framework] models` through OpenRouter would restore the v1 comparison.
- **Two v2 runs never merged.** Pull requests #8 (`observatory-2026-10-02`)
  and #9 (`observatory-2026-11-01`) hold v2 grades and claims that are not in
  the ledger on `main`. Merging them would conflict. Options: close them and
  keep the branches as archive, or port their ledger entries in a separate
  step. Undecided.
- **Cadence.** The first cycle was run in two days. From the second cycle
  on, one cohort a week gives each claim four weeks to move before it is
  graded again. A launchd job on the Mac calling `automation/weekly.sh` was
  offered and not yet set up.

## Verified live, and not

- Live: `run`, `close`, `weekly.sh` against GitHub, pause and continue on a
  budget cap, several runs on one day.
- Sandbox only: `close.sh` (pause, continue, complete, wait for merge).
- Never run: comparison lanes (`lane`) and the OpenRouter path.

## Working with Stefan

He is not a developer by trade. Write out git commands in full, keep answers
short and concrete, say which few decisions need him, and do not end replies
with a steering question. Never ask him to paste the API key into a chat.
