# Signals ledger

The persistent memory of the observatory. One file per theme, append-only.
Claims go in when a sweep logs them; grades go in when a later run checks
them against reality. Nothing is ever rewritten or deleted.

## Claim format

```markdown
### <theme>-YYYY-MM-NN
- Claim: <specific actor + observable expected event + timeframe>
- Horizon: <0–12 | 12–36 months> (logged YYYY-MM, resolve by YYYY-MM)
- Source: <URL, Mon YYYY: the page showing the baseline when the claim was logged>
- Origin: <the scenario this claim tests> (method v3 claims only)
- Baseline: <what was true on the day the claim was logged> (method v3 claims only)
- Status: open | confirmed | decayed | falsified | expired
- Grades:
 - YYYY-MM-DD: <grade>, <one sentence> (source: URL, Mon YYYY)
```

Rules:

- IDs are sequential within theme and month, never reused.
- `Status` mirrors the latest grade; `open` claims live under "Open claims",
 anything else under "Resolved claims".
- A grade other than `open` requires a source.
- Only `observatory/ledger.py` writes these files. The model proposes grades
 and claims as data; the code validates them and can only append a grade
 line, update a Status line, move a finished block to "Resolved claims", or
 add a new claim block.
- Each theme is graded once every four weeks, when its cohort runs.

## Where claims come from

- Method v3 (from 2026-12): every claim is a bet derived from a scenario. It
 asks whether the world is moving toward a future the model imagined, and
 its `Origin` line points at that scenario.
- Method v2 (2026-07 to 2026-10): claims came from a news sweep per theme.
 They have no `Origin` or `Baseline` line. They stay open and keep being
 graded until they resolve.

## Seeded claims (2026-02)

Claims tagged `Source: none, seeded from pre-ledger 2026-02 run (method v1,
ungrounded)` were extracted from the February 2026 run's Horizon
Classification bullets. That run performed no real research, so treat these
as low-confidence statements of model priors. Grading them is still
valuable: it measures the ungrounded baseline that method v2 must beat.

## CALIBRATION.md

Bounded memo of the pipeline's observed biases. Updated at each cycle close:
the model proposes changes and `observatory/calibration.py` applies them
within the bounds (max 10 active heuristics, each citing at least 2 real
claim IDs, each retired automatically after its expiry month unless
re-confirmed). Read only by the bets step, never by the imagination steps.
