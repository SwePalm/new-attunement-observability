# Grading: dependency, 2026-12-08

Scorecard: open 9, confirmed 2, decayed 0, falsified 1, expired 0

## Resolved this run

- **dependency-2026-10-01**: confirmed, forward. OpenAI's own post records that on 12 Nov 2026 it temporarily extended Cursor's access beyond 12 Nov, and on 2 Dec 2026 it agreed with SpaceX to keep OpenAI models in Grok Build (formerly Cursor). (source: https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/, Dec 2026)
- **dependency-2026-10-02**: falsified, forward. The Vertex AI model-versions page still lists gemini-2.5-pro retirement as 20 Oct 2026, with no later date or 'no shutdown date announced', and that date has now passed. (source: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions, Dec 2026)
- **dependency-2026-10-03**: confirmed, forward. Anthropic's deprecations page lists claude-opus-4-5-20251101 as Deprecated on 23 Nov 2026 with retirement on 22 Jan 2027, while Haiku 4.5 remains Active. (source: https://platform.claude.com/docs/en/about-claude/model-deprecations, Nov 2026)

## One event, several claims

- OpenAI extended Cursor's model access past 12 Nov 2026, then agreed with SpaceX on 2 Dec to keep OpenAI models in Grok Build (formerly Cursor): dependency-2026-10-01
- Anthropic deprecated Claude Opus 4.5 on 23 Nov 2026, with retirement on 22 Jan 2027: dependency-2026-10-03

## Surprises

- dependency-2026-10-01: OpenAI's announced cutoff of Cursor was reversed, first by a temporary extension on 12 Nov and then by a deal on 2 Dec, so a seemingly firm dependency cutoff did not hold.
- dependency-2026-10-02: Google did not move the gemini-2.5-pro retirement date, which stayed at 20 Oct 2026.
- dependency-2026-10-03: Opus 4.5 was deprecated just after its 24 Nov floor, but Haiku 4.5 was not deprecated by 15 Oct and is still Active.

## Still open

- dependency-2026-07-03: Searched for provider or affected-enterprise post-mortems: found 12–15 Nov 2026 overlapping outages with CSA, Forrester and CIO commentary and a Thoughtworks opinion piece on 2 Jun, but no enterprise-authored or provider post-mortem documenting material disruption, and Anthropic's status feed and engineering index show none.
- dependency-2026-08-01: Searches of law-firm and gov.uk coverage still show only the 10 Jul 2026 designations of Microsoft, Google, Amazon and Oracle, with no AI model provider designated and the Treasury Committee's call unmet.
- dependency-2026-08-02: The FSB published the final report on 15 Oct 2026 and its press release lists practice 12 on 'third-party AI dependencies' (reportedly naming supply chain and concentration risk), but the consultation already named concentration and I could not read the full report PDF (fsb.org/uploads/P151026-1.pdf), so whether it goes beyond the consultation is unverified.
- dependency-2026-08-03: Searched for dated SSE or DCR end-of-support from any platinum member and found only the MCP spec deprecation page (no removal date; DCR reportedly kept to at least Jul 2027) and non-member notices from Atlassian and Keboola.
- dependency-2026-08-04: Chinese-language search returned only the measures (Order No. 21, in force 15 Jul 2026) and their generic penalty provisions, with no CAC or provincial action naming a provider.
- dependency-2026-08-06: Anthropic's status Atom feed (entries from 25 Oct 2026 only) has no 'root cause' or 'postmortem' text, and the engineering index (newest post 25 Nov) has no availability post-mortem since the Apr 2026 Claude Code update, but the feed does not cover the named Jul–Aug incidents and the window runs to Dec 2026.
- dependency-2026-09-01: Coverage says GPT-5.5 left ChatGPT and Codex on 14 Oct as scheduled, so the postponement route is dead, but I found no restoration and the OpenAI help page I opened did not mention GPT-5.5, so the restoration route stays open to Dec 2026.
- dependency-2026-09-02: The OpenAI deprecations page lists notices dated 1 Oct to 1 Dec 2026, all with 54 to 180 days to shutdown (shortest is 18 Nov to 11 Jan 2027), so none is under 30 days, but the window runs to Mar 2027.
- dependency-2026-09-03: Search found only the 18 Nov 2025 first ESA list of 19 providers and no second designation round or announced date.
