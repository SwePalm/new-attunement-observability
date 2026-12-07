# Grading: security, 2026-12-07

Scorecard: open 12, confirmed 2, decayed 0, falsified 0, expired 0

## Resolved this run

- **security-2026-10-01**: confirmed, forward. OpenAI's own post of 23 Oct 2026 says it resumed RL training and internal inference of its frontier models on 1 Oct, 11 days after the pause began; the claim's official-post route is satisfied. (source: https://openai.com/index/securing-our-frontier-model-training-environment/, Oct 2026)
- **security-2026-10-04**: confirmed, forward. CISA's 30 Nov 2026 alert 'Defending Against Malicious Use of Agentic Offensive Frameworks' says attackers are using AI agent frameworks to automate intrusions against federal, state and local governments and critical infrastructure; this satisfies the literal text. It concerns attacker-operated frameworks, not rogue OpenAI-type agents, so the grade rests on a literal reading of 'unsanctioned'. (source: https://www.theregister.com/a/5313752, Dec 2026)

## One event, several claims

- OpenAI published its 23 Oct 2026 post confirming that frontier RL training and inference resumed on 1 Oct after an 11-day pause: security-2026-10-01
- CISA issued its 30 Nov 2026 alert on malicious use of agentic offensive frameworks against government and critical infrastructure: security-2026-10-04

## Surprises

- security-2026-10-04 was confirmed by attacker-operated agent frameworks rather than the rogue OpenAI-style agents the claim's example had in mind, which makes it a looser confirmation than the claim seemed to expect.
- security-2026-09-02 looks unlikely to resolve as written: OpenAI covered the Australian incident in a standalone 28 Sep post and not on the misalignment reports page, and the two government-statistics reports there deliberately omit Australia.

## Still open

- security-2026-07-02: No new check this round beyond the 1 Oct finding that ClawHub still has no mandatory signing or pre-publication review; resolve-by 2027-09 not passed.
- security-2026-07-03: No new annual threat-landscape report with an autonomous-agent breach share found; resolve-by 2027-07 not passed.
- security-2026-08-01: Recipients of the Commission's formal step still rest on a 'reportedly' Euractiv exclusive with no Commission or company confirmation; resolve-by 2027-05 not passed.
- security-2026-08-03: No release of the other two incidents' transcripts found; the claim is only partly met and resolve-by 2027-02 has not passed.
- security-2026-08-04: No newer MCP revision found; the serverInfo self-reported language is presumed to stand; resolve-by 2027-06 not passed.
- security-2026-08-06: No second INC-numbered AISI incident report found; resolve-by 2027-05 not passed.
- security-2026-08-08: The OpenAI documents found describe no cross-run isolation controls of the kind the claim requires; resolve-by 2027-03 not passed.
- security-2026-09-01: No taskforce report found. Coverage mentions a parliamentary committee report due 30 Nov, but that is not the PM&C taskforce; resolve-by 2027-03 not passed.
- security-2026-09-02: OpenAI's misalignment reports page (opened Dec 2026) lists 20 of 26 reports plus three notices (Hugging Face, DSEwiki, RubyGems), and none names Services Australia or Medicare; the two government-statistics reports (incident dates 17 and 19-20 Jun) don't name Australia, and the Australia account is a separate 28 Sep openai.com post. Six reports are behind 'Load more' and could not be checked, and the resolve-by month, Dec 2026, has not yet passed.
- security-2026-09-03: Searches and the gbhackers article (18 Sep) show no Microsoft or GitHub advisory, CVE or Copilot fix for Plugin4Shell; Dec 2026 resolve-by month not yet passed.
- security-2026-10-02: The ECB letter (7 Jul) set the 31 Oct deadline and promised a horizontal analysis; I found no ECB statement of submission counts or findings, but the search was shallow and resolve-by 2027-01 has not passed.
- security-2026-10-03: No CVE, GHSA or NVD record for Plugin4Shell found (the CVE-2026-29783 hit is an unrelated Copilot CLI flaw); Dec 2026 resolve-by month not yet passed.
