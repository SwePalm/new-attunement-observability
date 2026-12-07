# Handover: where the observatory stands

Written 2026-12-07, at the end of the conversation in which method v3 was
built. Read this first in a new conversation or a Claude Code session, then
`README.md` for the method and `proposals/2026-12-method-v3.md` for why it
is the way it is.

## State

- Method v3.0 is built, on branch `method-v3`, pull request #10.
- It runs on Stefan's Mac from `~/experiements/new-attunement-observability`,
  with a Python venv in `.venv` and a Claude Platform API key in `.env`. The
  key draws on the $100 monthly API credits of his Max plan. He does not want
  the key on GitHub, so there is no GitHub Actions run.
- Three single-theme trial runs have been made (cohort "custom"):

| Run folder | Theme | Result | Cost | Note |
|---|---|---|---|---|
| 2026-12-06 | labor | paused in exploration | $5.07 | unbounded answers, 4,400 to 7,600 words each |
| 2026-12-07 | trust | complete | $4.59 | still the unbounded code |
| 2026-12-08 | identity | complete | $1.37 | with the 700-word target and effort settings |

  The 2026-12-08 folder was run on 2026-12-07 with `--date`, before runs
  could share a day. Its ledger grade lines carry 2026-12-08.
- No full cohort has run yet. No cycle has been closed.

## Decisions Stefan has made

- Upgrade the existing repo, not a new one. Rebuild as a program on the
  Agent SDK with an API key.
- Minimal bias: theme as the only ground, the model defines the question,
  explores and writes the scenario with as little guidance as possible.
- The exploration (five loops of question and answer) is the heart.
- 22 themes every month, as four weekly cohorts. Budget $25 per run.
- Run on the Mac. Review by pull request.

## Decisions made for him that he has not confirmed

He was told about each and did not object, which is not the same as agreeing.

1. Claims are now bets derived from scenarios, not from a news sweep.
2. PESTLE and forces-and-feelings are removed.
3. `prompts/lens.md` was adapted from his v1 context text. He was invited to
   rewrite it in his own words.
4. `answer_words = 700` for exploration answers.

## What to watch

- **Grading depth.** In the identity trial the grader read about 28,000
  tokens for $0.09, the bets step 200,000. It may be opening too few pages.
  Judge after the first full cohort; there is about $60 a month of headroom
  to spend on it (research effort, or a stronger research model).
- **Cost per theme** is based on one sample at $1.37. The table "Where the
  money went" in each `RUN.md` is the instrument for this.
- **Exploration quality.** In all three trials the five lenses differed in
  kind and the questions were sharp. Check that 700-word answers still end
  on a finished thought.
- **Never verified live:** the cycle close (`close`), comparison lanes
  (`lane`), the OpenRouter path, and `automation/weekly.sh` against real
  GitHub (it was tested in a sandbox repository only).

## Next steps

1. Finish or leave the paused labor run (`python -m observatory run --date
   2026-12-06 --budget 8`). While it is paused, a plain `run` continues it.
2. Merge pull request #10.
3. First full cohort: `./automation/weekly.sh` (rules-and-power, six themes).
4. After four cohorts: `python -m observatory close`.
5. When the weekly run is trusted: a launchd job on the Mac that calls
   `automation/weekly.sh`.

## Working with Stefan

He is not a developer by trade. Write out git commands in full, keep answers
short and concrete, say which few decisions need him, and do not end replies
with a steering question. Never ask him to paste the API key into a chat.
