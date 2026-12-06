# Prompts

These thirteen files are the method. Each is sent to the model as it stands,
with the `{placeholders}` filled in by `observatory/steps.py` and
`observatory/close.py`. There is no system prompt and no hidden instruction
anywhere else.

| File | Step | Sees | Web |
|---|---|---|---|
| `lens.md` | the observatory's standpoint, included in the imagination prompts | | |
| `question.md` | question | theme, date, questions asked before | yes |
| `explore-open.md` | exploration, opening answer | theme, question | no |
| `explore-ask.md` | exploration, the asker in each loop | transcript so far | no |
| `explore-answer.md` | exploration, the answer in each loop | transcript, lens, question | no |
| `scenario.md` | scenario | the full exploration | no |
| `bets.md` | bets | scenario, calibration heuristics, open claims | yes |
| `grade.md` | grade | the theme's open claims | yes |
| `calibrate.md` | cycle close | calibration memo, the cycle's grades | no |
| `delta.md` | cycle close | grades, bets, calibration | no |
| `framework.md` | cycle close | the 22 scenarios | no |
| `meta.md` | cycle close | the frameworks, the previous meta | no |
| `outlook.md` | cycle close | the 22 scenarios | no |

`lens.md` is the one place where the observatory's own point of view enters
the imagination steps. It is short on purpose. If a run's questions all sound
alike, look here first.

Changing any of these files changes what a run produces, so it needs a
proposal and a new `METHOD_VERSION`. Shorter is usually better: every
sentence added to `question`, `explore-*` or `scenario` narrows what the
model can imagine.
