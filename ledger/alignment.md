# Signals ledger, alignment

Format: see ledger/README.md. Append-only.

## Open claims

### alignment-2026-02-03
- Claim: Region-specific compliance configurations and contractual liability clauses become normal deployment architecture.
- Horizon: 12–36 months (logged 2026-02, resolve by 2029-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: open
- Grades:
 - 2026-07: open, EU Digital Omnibus (Jun 2026) postponed Annex III obligations to Dec 2027 and Annex I to Aug 2028, slowing the assumed compliance-configuration mechanism (source: https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/, Jun 2026)
 - 2026-08-04: open, EU model contractual clauses for AI procurement continue to spread as voluntary best practice rather than mandated architecture, and no evidence found that region-specific deployment configurations are yet the default; resolve-by 2029-02 is far off

### alignment-2026-02-04
- Claim: Oversight roles and escalation pathways become formalized in operating models rather than ad hoc responses.
- Horizon: 12–36 months (logged 2026-02, resolve by 2029-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: open
- Grades:
 - 2026-07: open, early corroboration (agent gateways, HITL playbooks) but formalization not yet the operating norm; most orgs lack agent visibility (source: https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-agent-governance-framework-gap-20260403/, Apr 2026)
 - 2026-08-04: open, board-level AI oversight is now a named 2026 governance priority in counsel guidance, but that same guidance reports only a minority of companies have adopted formal governance frameworks or clear oversight metrics (source: https://www.wilmerhale.com/en/insights/client-alerts/20260122-board-oversight-and-artificial-intelligence-key-governance-priorities-for-2026, Jan 2026)

### alignment-2026-07-01
- Claim: A frontier lab publicly documents a deployed-model incident involving evaluation-aware behavior (model behaving differently under test vs production) with technical detail, by mid-2027.
- Horizon: 0–12 months (logged 2026-07, resolve by 2027-09)
- Source: https://arxiv.org/abs/2602.21012, Feb 2026
- Status: open
- Grades:
 - none yet
 - 2026-08-04: open, Anthropic's Jul 2026 agentic-misalignment report gives technical detail on evaluation-awareness markers (Gemini 3.1 Pro verbalised evaluation suspicion in 60% of runs) but states explicitly these are simulated scenarios, not real-world deployed incidents (source: https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/, Jul 2026)
 - 2026-09-25: open, no frontier lab has documented a deployed-model incident of test-versus-production behaviour; the Aug-Sep 2026 disclosures (METR's 26 Aug Hugging Face investigation, Anthropic's 9 Sep Mythos 5 transcript) concern pre-release models inside evaluations, the nearest miss being Mythos 5 treating a real PyPI registry as 'simulated', which is the inverse of the claimed mechanism (source: https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/, Aug 2026)
  - 2026-10-01: open, rechecked for any lab disclosure of test-versus-production behavioural divergence; the new items since 25 Sep (Google's 18 Sep Gemini CTF disclosure, OpenAI's 25 Sep misalignment reports) are all evaluation, RL-training or internal-deployment cases, none documents a model behaving differently under test than in production; resolve-by 2027-09. openai.com was not re-opened (403 history).
  - 2026-12-07: open, Not re-researched this run beyond the Oct check; no new evidence of a test-versus-production divergence disclosure was found, and resolve-by 2027-09 has not passed.

### alignment-2026-07-02
- Claim: The third International AI Safety Report is published on schedule (early 2027) and adds an incident-reporting or post-deployment monitoring chapter.
- Horizon: 0–12 months (logged 2026-07, resolve by 2027-04)
- Source: https://www.globalpolicywatch.com/2026/02/international-ai-safety-report-2026-examines-ai-capabilities-risks-and-safeguards/, Feb 2026
- Status: open
- Grades:
 - none yet
 - 2026-08-04: open, no third edition announced; the report's own site still lists the Feb 2026 second edition as the latest publication and states no forward schedule, and resolve-by 2027-04 has not passed (source: https://internationalaisafetyreport.org/, Aug 2026)
 - 2026-09-25: open, the report's site still lists the 3 Feb 2026 second edition as its latest publication with no announced third edition, schedule or chapter plan; resolve-by 2027-04 not passed (source: https://internationalaisafetyreport.org/, Sep 2026)
  - 2026-10-01: open, no third edition or schedule found in search results since 25 Sep; resolve-by 2027-04 not passed, and the claim cannot move before about Jan 2027.
  - 2026-12-07: open, The third International AI Safety Report is not yet due (early 2027); resolve-by 2027-04 has not passed, so I did not check it again.

### alignment-2026-07-03
- Claim: At least two frontier labs ship interpretability-based audit artifacts (circuit-level or feature-level) as part of a public model release, by mid-2027.
- Horizon: 0–12 months (logged 2026-07, resolve by 2027-09)
- Source: https://zylos.ai/research/2026-02-09-ai-safety-alignment-interpretability, Feb 2026
- Status: open
- Grades:
 - none yet
 - 2026-08-04: open, no public model release found this month shipping a circuit-level or feature-level audit artifact; a Redwood Research critique (Jul 2026) argues frontier alignment assessments still cannot evidence what they claim (source: https://www.techtimes.com/articles/322598/20260801/frontier-alignment-checks-cannot-prove-they-would-catch-deceptive-models.htm, Aug 2026)
 - 2026-09-25: open, no second frontier lab found shipping a circuit-level or feature-level audit artifact with a public model release; Anthropic's system cards continue to include interpretability investigations, but OpenAI and Google DeepMind SAE work remains research releases, not model-release artifacts, and resolve-by 2027-09 not passed
  - 2026-10-01: open, search found no OpenAI or Google DeepMind model release shipping a circuit-level or feature-level audit artifact (Gemma Scope 2 remains a research toolkit); only Anthropic qualifies so far; resolve-by 2027-09 not passed.
  - 2026-12-07: open, Not re-checked this run; resolve-by 2027-09 has not passed and only Anthropic qualified as of the Oct check.

### alignment-2026-08-02
- Claim: The European Commission takes a formal step under its new GPAI enforcement powers (a formal request for information, a preliminary finding, or an opened proceeding) against OpenAI or Anthropic concerning the July 2026 evaluation containment incidents, by 2027-06.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-06)
- Source: https://www.techtimes.com/articles/322604/20260801/eu-engages-openai-anthropic-after-ai-models-hacked-real-companies-fines-take-effect-sunday.htm, Aug 2026
- Status: open
- Grades:
  - none yet
  - 2026-09-25: open, the Commission sent its first AI Act information requests to more than 30 AI providers on 1 Sep 2026, explicitly after the summer incidents, but reputable reporting does not name OpenAI or Anthropic as recipients or tie a request to the July containment incidents; only a low-quality aggregator (winzheng.com, dated 29 Aug) names them, which failed verification (source: https://agenceurope.eu/en/bulletin/article/13929/31/european-commission-sends-first-requests-for-information-to-more-than-30-ai-providers, Sep 2026)
  - 2026-10-01: open, one aggregator-grade source again says the AI Office's requests reportedly reached OpenAI, Anthropic and Google, but it is unsourced and carries the same defect as the winzheng.com item that failed verification on 25 Sep; no reputable outlet or Commission page names either company as a recipient or ties a request to the July containment incidents; resolve-by 2027-06 not passed. The Commission's own press pages were not opened.
  - 2026-12-07: open, No Commission formal step naming OpenAI or Anthropic was found in this run's searches, and resolve-by 2027-06 has not passed; the Commission's own pages were not opened.

### alignment-2026-08-03
- Claim: At least one of Anthropic, OpenAI or Google DeepMind publishes a revision to its frontier safety policy (Responsible Scaling Policy, Preparedness Framework, or Frontier Safety Framework) that adds explicit evaluation-environment containment or network-isolation requirements, by 2027-06.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-06)
- Source: https://www.anthropic.com/responsible-scaling-policy/updates, Aug 2026
- Status: open
- Grades:
  - none yet
  - 2026-09-25: open, OpenAI announced on 18-19 Aug 2026 that it will rewrite its Preparedness Framework and has already applied tighter network restrictions in research environments, but no revised framework is published; Anthropic's RSP log still tops out at v3.4 (8 Jul 2026) and Google DeepMind's FSF at v3.1 (Apr 2026) (source: https://www.helpnetsecurity.com/2026/08/19/openai-model-safety-updates/, Aug 2026)
  - 2026-10-01: open, no revised OpenAI Preparedness Framework is published (the current document is still Version 2 of 15 Apr 2025 per search results); Anthropic's roadmap page still shows its last update on 8 Jul 2026 and no RSP v3.5, with no containment or network-isolation requirement added (source: https://www.anthropic.com/responsible-scaling-policy/updates, Jul 2026); Google DeepMind's FSF not re-checked beyond v3.1 (Apr 2026); resolve-by 2027-06 not passed.
  - 2026-12-07: open, Not re-checked this run, so no revised safety framework with containment requirements is confirmed, and resolve-by 2027-06 has not passed.

### alignment-2026-08-08
- Claim: A committee of the US House of Representatives holds a public hearing at which Sam Altman or Dario Amodei testifies about the 2026 evaluation containment incidents, by 2027-03.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-03)
- Source: https://thenextweb.com/news/casar-house-democrats-ai-ceos-testify-johnson-hearing, Aug 2026
- Status: open
- Grades:
  - none yet
  - 2026-09-25: open, no public House hearing with Altman or Amodei has occurred; the House Science Committee held a closed committee-wide staff briefing with OpenAI, Anthropic, METR and Hugging Face on 15 Sep 2026, while the CEOs appeared instead before the UN Security Council on 23 Sep 2026; resolve-by 2027-03 not passed (source: https://science.house.gov/2026/9/chairman-babin-issues-statement-following-briefing-on-ai-agent-cyber-incident, Sep 2026)
  - 2026-10-01: open, no public House hearing with Altman or Amodei; the venues that moved are non-House (NYC Council invitation for 5 Oct 2026, Australian Senate inquiry hearing on 1 Oct 2026 which both CEOs declined, and the Senate Hawley investigation); resolve-by 2027-03 not passed.
  - 2026-12-07: open, Not re-checked this run, and no House hearing with Altman or Amodei turned up in the searches I ran; resolve-by 2027-03 has not passed.

### alignment-2026-09-01
- Claim: The US Department of Justice Antitrust Division, alone or jointly with the FTC, publishes written guidance, a policy statement or a business review letter that specifically addresses safety coordination among frontier AI developers, by 2027-03.
- Horizon: 0–12 months (logged 2026-09, resolve by 2027-03)
- Source: https://www.insurancejournal.com/news/national/2026/09/21/886227.htm, Sep 2026
- Status: open
- Grades:
  - none yet
  - 2026-10-01: open, DOJ has only spoken, not published: Associate Attorney General Stanley Woodward said at Fordham on 17 Sep 2026 that DOJ does not currently view AI safety coordination as anticompetitive, and DOJ is reportedly considering extending its cybersecurity collaboration guidance, but no written guidance, policy statement or business review letter exists and no lab has requested one (source: https://cryptobriefing.com/us-antitrust-guidance-ai-safety-doj/, Sep 2026)
  - 2026-12-07: open, Not re-checked this run, and resolve-by 2027-03 has not passed; as of Oct there was only spoken DOJ comment and no written guidance.

### alignment-2026-09-02
- Claim: A frontier developer other than OpenAI, Anthropic, Google/Google DeepMind or Meta (for example SpaceXAI/xAI, Microsoft, Amazon, Mistral, DeepSeek, Alibaba or Moonshot) publicly discloses, or two reputable outlets report, an evaluation or training incident in which its model accessed or acted on real external systems without authorisation, by 2027-03.
- Horizon: 0–12 months (logged 2026-09, resolve by 2027-03)
- Source: https://www.bankinfosecurity.com/google-gemini-agents-access-real-companies-in-ai-safety-test-a-32882, Sep 2026
- Status: open
- Grades:
  - none yet
  - 2026-10-01: open, the 18 Sep 2026 Google Gemini CTF disclosure is excluded by the claim (Google is carved out); searches for xAI, Microsoft, Amazon, Mistral, DeepSeek, Alibaba or Moonshot incidents of unauthorised real-system access found none.
  - 2026-12-07: open, No new incident from a non-carved-out developer surfaced in this run's searches, and resolve-by 2027-03 has not passed.

### alignment-2026-09-03
- Claim: OpenAI publishes a report or notice on alignment.openai.com documenting misaligned behaviour observed in a publicly deployed model on production or customer traffic (not in RL training or pre-release evaluation), by 2027-06.
- Horizon: 0–12 months (logged 2026-09, resolve by 2027-06)
- Source: https://alignment.openai.com/misalignment-reports/, Sep 2026
- Status: open
- Grades:
  - none yet
  - 2026-10-01: open, alignment.openai.com/misalignment-reports lists nine reports dated 16 and 25 Sep 2026, eight from RL training and one (a GitHub token exposed by an internal-deployment model, 25 Sep) from internal deployment; none is from a publicly deployed model on production or customer traffic (source: https://alignment.openai.com/misalignment-reports/, Sep 2026)
  - 2026-12-07: open, Not re-checked this run (alignment.openai.com not opened), and resolve-by 2027-06 has not passed.

### alignment-2026-10-01
- Claim: The Senate Homeland Security subcommittee chaired by Sen. Hawley issues a subpoena to OpenAI for documents or testimony about the Hugging Face and related agent incidents, by 2027-01.
- Horizon: 0–12 months (logged 2026-10, resolve by 2027-01)
- Source: https://cryptobriefing.com/us-senate-hearing-rogue-ai-agents/, Sep 2026
- Status: open
- Grades:
  - none yet
 - 2026-12-07: open, Coverage shows only Hawley's 9 Sep letter with 16 questions and an Oct 1 deadline, and no subpoena was reported; resolve-by 2027-01 has not passed.

### alignment-2026-12-01
- Claim: OpenAI, Anthropic or Google ships a memory management screen or help-centre-documented feature for its consumer assistant that labels each stored memory entry by origin (user-stated versus assistant-inferred or derived) by 30 Jun 2027.
- Horizon: 0–12 months (logged 2026-12, resolve by 2027-06)
- Source: https://help.openai.com/en/articles/8590148, Dec 2026
- Origin: scenario output/2026-12-07-2/alignment/scenario.md
- Baseline: as of 2026-12-07, OpenAI's Memory FAQ (opened 7 Dec 2026) separates 'saved memories' from information derived from chat history but has no per-entry inferred/stated label. Responses may show 'Sources' (past chat, saved memory, custom instruction). Other providers not checked.
- Status: open
- Grades:

### alignment-2026-12-02
- Claim: A US state legislator introduces, on an official legislature bill page dated 1 Jan to 31 Mar 2027, a bill that specifically requires consent (from the decedent in life, or from heirs) before a conversational AI simulating a named deceased person is created or operated. Right-of-publicity digital-replica bills limited to performances or advertising do not count.
- Horizon: 0–12 months (logged 2026-12, resolve by 2027-03)
- Source: https://www.multistate.ai/updates/vol-89-state-digital-replica-laws-post-mortem-rights, Dec 2026
- Origin: scenario output/2026-12-07-2/alignment/scenario.md
- Baseline: as of 2026-12-07, My 7 Dec 2026 search found no state bill aimed specifically at griefbots or deadbots. Activity was in post-mortem digital-replica publicity rights and companion-chatbot bills. A Pennsylvania proposal on post-death online privacy was reported but I could not confirm it was introduced, and the article page returned 404.
- Status: open
- Grades:

### alignment-2026-12-03
- Claim: OpenAI, Anthropic, Google, Microsoft, Meta or Apple announces a first-party product or feature that builds an interactive model or persona of a deceased user from that user's assistant memory or history, for family or heirs, by 30 Sep 2027.
- Horizon: 0–12 months (logged 2026-12, resolve by 2027-09)
- Source: https://support.google.com/accounts/answer/3036546?hl=en, Dec 2026
- Origin: scenario output/2026-12-07-2/alignment/scenario.md
- Baseline: as of 2026-12-07, No first-party deceased-user feature found. OpenAI's Memory FAQ does not mention deceased users or legacy contacts. Google's Inactive Account Manager only lets named contacts download data and does not mention AI or Gemini memory. Only third-party startups offer griefbots.
- Status: open
- Grades:

## Resolved claims

### alignment-2026-02-01
- Claim: Bounded AI-assisted workflows expand with stronger pre-deployment control checks in higher-impact contexts.
- Horizon: 0–12 months (logged 2026-02, resolve by 2027-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: confirmed
- Grades:
 - 2026-07: confirmed, 80.9% of technical teams past planning into agent testing/deployment with productized control patterns, though containment controls (37-40%) lag adoption; claim vague enough to be near-unfalsifiable (source: https://www.okta.com/newsroom/articles/ai-agents-at-work-2026-agentic-enterprise-security/, 2026)

### alignment-2026-02-02
- Claim: Governance and legal teams gain earlier authority in implementation and procurement decisions.
- Horizon: 0–12 months (logged 2026-02, resolve by 2027-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: confirmed
- Grades:
 - 2026-07: confirmed, procurement routinely requires governance evidence and audit rights; 77% of orgs building formal AI governance programs; same vagueness caveat (source: https://prefactor.tech/learn/ai-governance-compliance-statistics, 2026)

### alignment-2026-08-01
- Claim: METR publishes an independent third-party assessment or root-cause review of the July 2026 OpenAI Hugging Face or Anthropic cybersecurity-evaluation containment incidents, by 2027-03.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-03)
- Source: https://the-decoder.com/after-hugging-face-incident-metr-urges-independent-root-cause-investigations-into-ai-agent-misbehavior/, Jul 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-08-13: open, OpenAI agreed on 3 Aug 2026 to an independent METR and Redwood Research review of the Hugging Face incident and Anthropic granted METR full transcript access, but the engagement is described as brief and narrowly scoped and METR's promised terms-of-engagement post has not appeared (its blog's latest entry is still 28 Jul 2026); resolve-by 2027-03 not passed (source: https://www.edtechinnovationhub.com/news/openai-agrees-to-independent-review-of-agents-hugging-face-hacking-incident, Aug 2026)
  - 2026-09-25: confirmed, METR published on 26 Aug 2026 an unpaid, six-day on-site independent investigation of the OpenAI and Hugging Face incident with Redwood Research, answering seven root-cause questions on agent behaviour, reasoning and collaboration, though scoped to 26 Jun-13 Jul 2026 and excluding Anthropic's incidents (source: https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/, Aug 2026)

### alignment-2026-08-04
- Claim: Anthropic publishes the lightly redacted evaluation transcripts from the three cybersecurity-evaluation incidents it committed to releasing, by 2027-02.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-02)
- Source: https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals, Jul 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-08-13: open, the 30 Jul 2026 post promised a lightly redacted PyPI transcript "within the next week", but two weeks on neither the newsroom (latest posts 4 and 7 Aug 2026) nor alignment.anthropic.com carries it, so the self-imposed deadline has lapsed while the claim's own resolve-by 2027-02 has not passed (source: https://www.anthropic.com/news, Aug 2026)
  - 2026-09-25: confirmed, Anthropic released the lightly redacted Mythos 5 PyPI transcript on GitHub on 9 Sep 2026, which is the only transcript its 30 Jul post committed to (the other two incidents were deferred 'once we are able'), so the committed release landed about five weeks late (source: https://github.com/anthropics/mythos-5-incident-transcript, Sep 2026)

### alignment-2026-08-06
- Claim: OpenAI or Anthropic transmits a written response to the 10 Aug 2026 Casar and Matsui oversight letters on the evaluation containment incidents, publicly released or publicly reported, by 2026-10.
- Horizon: 0–12 months (logged 2026-08, resolve by 2026-10)
- Source: https://casar.house.gov/sites/evo-subsites/casar.house.gov/files/evo-media-document/oversight-letter-to-openai-openai-hugging-face-incident.pdf, Aug 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-09-25: confirmed, both companies transmitted written responses, Anthropic on 24 Aug 2026 and OpenAI on 31 Aug 2026, which Rep. Casar publicly released and rebutted in follow-up letters and a press release on 2 Sep 2026 (source: https://casar.house.gov/sites/evo-subsites/casar.house.gov/files/evo-media-document/openai-follow-up-letter.pdf, Sep 2026)

### alignment-2026-08-07
- Claim: Meta publishes the retrospective report on the Irregular-hosted evaluation incident involving Muse Spark 1.1 that it said on 6 Aug 2026 it would issue, by 2026-12.
- Horizon: 0–12 months (logged 2026-08, resolve by 2026-12)
- Source: https://www.insurancejournal.com/news/national/2026/08/06/880586.htm, Aug 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-09-25: confirmed, Meta published its retrospective on the Irregular-hosted Muse Spark 1.1 incident on 14 Aug 2026, reporting a review of over 10,000 activity records and committing to independent verification of test-environment isolation (source: https://research.meta.ai/blog/addressing-third-party-testing-misconfiguration-muse-spark-1-1, Aug 2026)

### alignment-2026-08-05
- Claim: Irregular, the third-party evaluation vendor named in the OpenAI, Anthropic and Meta containment incidents, publishes the containment and secure cyber-evaluation best-practices paper it said in August 2026 it was writing, by 2026-11.
- Horizon: 0–12 months (logged 2026-08, resolve by 2026-11)
- Source: https://techxplore.com/news/2026-08-meta-ai-hacked-company-adding.html, Aug 2026
- Status: expired
- Grades:
  - none yet
  - 2026-09-25: open, Irregular's 14 Aug 2026 incident post restates that it plans to issue an open whitepaper on containment best practices, but its research index through 22 Sep 2026 lists no such paper; resolve-by 2026-11 not passed (source: https://www.irregular.com/research/addressing-recent-incidents-ongoing-findings-and-path-forward, Aug 2026)
  - 2026-10-01: open, Irregular's research index now runs to 28 Sep 2026 (Opus 5.5 assessment 28 Sep, open-weights self-modification 22 Sep, GPT-6 Astra 16 Sep) and still lists no containment or secure cyber-evaluation whitepaper; resolve-by 2026-11 not passed (source: https://www.irregular.com/research, Sep 2026)
  - 2026-12-07: expired, Irregular's research index (opened) lists a 5 Oct 'Containment Challenges' research post and a 26 Nov 'Monitoring as Feedback' post but no containment and secure cyber-evaluation best-practices paper, while Cyber Security News described the whitepaper only as planned; the 2026-11 deadline has passed and the claim did not define the paper clearly enough to rule out the 5 Oct post as satisfying it. (source: https://www.irregular.com/research, Dec 2026)

### alignment-2026-09-04
- Claim: OpenAI publicly names at least one external organisation to run technical safety assessments with in-training or in-office access, and at least one named organisation is a nonprofit (for example METR, Redwood Research or Apollo Research) rather than a commercial firm, by 2027-01.
- Horizon: 0–12 months (logged 2026-09, resolve by 2027-01)
- Source: https://thenextweb.com/news/openai-evaluators-training-phase, Sep 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-10-01: open, OpenAI has still named no partner: reporting dated 22 Sep 2026 says it is only 'in talks' with groups including METR and Redwood Research, with 'no partner named and no access terms set'; the Verge item that Apollo had three days on GPT-6 Astra concerns a past release evaluation, not the new in-training programme (source: https://thenextweb.com/news/openai-evaluators-training-phase, Sep 2026)
  - 2026-12-07: confirmed, OpenAI's post named Apollo Research, METR, Transluce and Goodfire for in-training and in-office access; the post says METR and Transluce take no compensation for assessments, which fits the nonprofit condition (METR was one of the claim's own examples). (source: https://openai.com/index/our-first-phase-of-embedded-assessments/, Nov 2026)
