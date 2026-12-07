# Signals ledger, intelligence

Format: see ledger/README.md. Append-only.

## Open claims

### intelligence-2026-02-03
- Claim: Region-specific compliance configurations and contractual liability clauses become normal deployment architecture.
- Horizon: 12–36 months (logged 2026-02, resolve by 2029-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: open
- Grades:
 - 2026-07: open, EU Digital Omnibus (Jun 2026) postponed Annex III obligations to Dec 2027 and Annex I to Aug 2028, slowing the assumed compliance-configuration mechanism (source: https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/, Jun 2026)
 - 2026-08-04: open, v1 seed retired from scoring per CLAUDE.md; horizon runs to 2029-02 and no decisive movement found this month

### intelligence-2026-02-04
- Claim: Oversight roles and escalation pathways become formalized in operating models rather than ad hoc responses.
- Horizon: 12–36 months (logged 2026-02, resolve by 2029-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: open
- Grades:
 - 2026-07: open, early corroboration (agent gateways, HITL playbooks) but formalization not yet the operating norm; most orgs lack agent visibility (source: https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-agent-governance-framework-gap-20260403/, Apr 2026)
 - 2026-08-04: open, v1 seed retired from scoring per CLAUDE.md; horizon runs to 2029-02 and no decisive movement found this month

### intelligence-2026-07-02
- Claim: Production failure rates improve materially: a credible audit reports frontier-model production success above 80% (vs ~67% in 2026) by mid-2027.
- Horizon: 0–12 months (logged 2026-07, resolve by 2027-09)
- Source: https://venturebeat.com/security/frontier-models-are-failing-one-in-three-production-attempts-and-getting-harder-to-audit, 2026
- Status: open
- Grades:
 - 2026-08-04: open, no audit yet reports frontier production success above 80%, and the largest new telemetry sample points the other way (56.6% success across 4.5M runs on 6,259 deployed agents), but 13 months remain on the horizon (source: https://www.foundra.ai/key-reads/ai-agent-production-reliability-testing-2026, Jul 2026)
 - 2026-09-25: open, no credible audit reports frontier-model production success above 80%; the closest new figure found is a Salesforce optimization study lifting enterprise task success from 29.2% to 78.0% on an open-weights model under tuned conditions, which is neither frontier nor a production audit (source: https://404kresearch.substack.com/p/404k-semi-ai-ai-model-weekly-2026-472, Sep 2026)
 - 2026-10-02: open, a search for new production-reliability audits of frontier models found no figure above 80% (the latest circulating numbers remain the ~67% VentureBeat figure and the 56.6% deployed-agent telemetry), and 11 months remain on the horizon
 - 2026-12-07: open, Searched for new production-reliability audits and found only the earlier ~33% failure (~67% success) coverage and Princeton HAL reliability material, with no credible audit above 80%; the resolve-by month (2027-09) is still ahead.

### intelligence-2026-08-02
- Claim: The US federal government publicly publishes the EO 14409 covered-frontier-model designation framework or its criteria, via Federal Register notice or an official NSA, NIST, CISA or OSTP publication, by 2027-02.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-02)
- Source: https://finance.yahoo.com/technology/ai/articles/white-house-ai-framework-deadline-002011007.html, Jul 2026
- Status: open
- Grades:
  - none yet
  - 2026-09-25: open, a Federal Register API query for "frontier model" and for "14409" over documents published since 2026-08-01 returns zero results, and the CAISI page carries no designation framework or criteria through 25 Sep 2026 (source: https://www.federalregister.gov/api/v1/documents.json, Sep 2026)
  - 2026-10-02: open, the Federal Register API again returns zero documents for "frontier model" published since 2026-08-01, the CAISI page lists nothing after its 17 Sep 2026 GLM-5.3 item, and coverage through Oct 2026 still describes the EO 14409 designation process and criteria as classified and unpublished (NSA, CISA and OSTP pages not checked directly)
  - 2026-12-07: open, A search found only the June 2026 Federal Register text of EO 14409 and an August 2026 Cloud Security Alliance note saying the framework, benchmark and threshold were finished but kept classified, with no later publication found (NSA, CISA, OSTP and Federal Register pages not checked directly).

### intelligence-2026-08-03
- Claim: The US Department of Commerce or BIS imposes a new export-control access restriction on a named frontier AI model that is first released after 2026-08-04, by 2027-05.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-05)
- Source: https://www.csis.org/analysis/department-commerce-restricted-access-anthropics-latest-models-what-comes-next, Jun 2026
- Status: open
- Grades:
  - none yet
  - 2026-09-25: open, BIS press releases for Aug and Sep 2026 contain no AI model action, and the post-2026-08-04 frontier releases checked (Claude Opus 5.5 on 22 Sep 2026, GPT-6 Astra on 3 Sep 2026) launched with no reported access restriction (source: https://www.bis.gov/news-updates, Sep 2026)
  - 2026-10-02: open, no Commerce or BIS access restriction on a post-2026-08-04 model was found; the 28 Sep 2026 White House (Office of the National Cyber Director) request that OpenAI and Anthropic hold new models back from the UK AI Security Institute is not a Commerce or BIS action, and Gemini 4 Argon (30 Sep 2026) is limited to trusted cyber defenders by Google itself
  - 2026-12-07: open, The only new BIS item found is a Nov 2026 interim final rule on remote access to controlled computing power, which is not a restriction on a named post-2026-08-04 model (summary seen via Gibson Dunn; the rule text itself was not opened).

### intelligence-2026-09-02
- Claim: NIST's Center for AI Standards and Innovation (CAISI) publishes on nist.gov an assessment or evaluation of a model developed by a US company (for example OpenAI, Anthropic, Google, SpaceXAI or Meta), by 2027-03. Every CAISI model assessment published in 2026 through 2026-09-25 covers a PRC model.
- Horizon: 0–12 months (logged 2026-09, resolve by 2027-03)
- Source: https://www.nist.gov/caisi, Sep 2026
- Status: open
- Grades:
  - none yet
  - 2026-10-02: open, the CAISI page lists no assessment of a US-company model through 2 Oct 2026 (latest items: GLM-5.3 on 17 Sep, Kimi K3 on 23 Jul, GLM-5.2 on 17 Jul, all PRC models), and CAISI reportedly has no permanent director since July 2026
  - 2026-12-07: open, The CAISI page lists nothing as of Dec 2026 that evaluates a US-company model: the latest items are a 24 Nov SI-uplift draft practice document, a 16 Oct incident-readiness document, and the GLM-5.3 and Kimi K3 assessments.

### intelligence-2026-12-01
- Claim: Google (Alphabet) or Microsoft publicly confirms, or is reported by two major outlets as having told employees, that AI usage volume (tokens, adoption dashboards or usage counts) no longer counts as a criterion in employee performance reviews, by 2027-04.
- Horizon: 0–12 months (logged 2026-12, resolve by 2027-04)
- Source: https://the-decoder.com/meta-drops-ai-usage-from-engineer-performance-reviews-after-tokenmaxxing-backfires/, Sep 2026
- Origin: scenario output/2026-12-07-4/intelligence/scenario.md
- Baseline: as of 2026-12-07, Meta dropped AI usage and token counts from engineer reviews (memo reported 8 Sep 2026). Amazon and Duolingo are reported to have backed off similar metrics. Google was reported as factoring AI use into this year's review cycle. No Google or Microsoft reversal found as of 7 Dec 2026. Not yet verified from primary sources.
- Status: open
- Grades:

### intelligence-2026-12-02
- Claim: The ACGME, the GMC, or a UK medical royal college (RCP, RCS, RCPsych, RCGP or RCPCH) publishes official guidance, a curriculum statement or a training standard that explicitly recommends or requires deliberate AI-free or unassisted practice periods for trainees or clinicians, citing deskilling or automation bias, by 2027-06.
- Horizon: 0–12 months (logged 2026-12, resolve by 2027-06)
- Source: https://www.healio.com/news/nephrology/20261030/a-slippery-slope-is-ai-eroding-clinical-skills, Oct 2026
- Origin: scenario output/2026-12-07-4/intelligence/scenario.md
- Baseline: as of 2026-12-07, As of Dec 2026 the deskilling and 'AI-free zones' proposals found are journal features and trade commentary (Healio Oct 2026, BJPsych feature). No regulator or college guidance was found in search. Primary sites not exhaustively checked.
- Status: open
- Grades:

### intelligence-2026-12-03
- Claim: NHS England, or the NHS Supply Chain or NHS SBS framework documents it endorses, publishes standard contract terms or procurement requirements for AI clinical tools (ambient scribing or decision support) that restrict suppliers from using clinician interaction data (edits, overrides, usage telemetry) to train or improve models without explicit opt-in, by 2027-06.
- Horizon: 0–12 months (logged 2026-12, resolve by 2027-06)
- Source: https://www.england.nhs.uk/long-read/guidance-on-the-use-of-ai-enabled-ambient-scribing-products-in-health-and-care-settings/, Jul 2026
- Origin: scenario output/2026-12-07-4/intelligence/scenario.md
- Baseline: as of 2026-12-07, NHS England's ambient scribing guidance and AVT supplier registry cover DSPT, DPIA, DCB0129/0160 and UK GDPR compliance, but search found no public standard clause on vendor use of clinician interaction or telemetry data for model training. Individual contract data-use terms are not public.
- Status: open
- Grades:

## Resolved claims

### intelligence-2026-07-01
- Claim: A frontier model scores above 50% on Humanity's Last Exam by mid-2027.
- Horizon: 0–12 months (logged 2026-07, resolve by 2027-09)
- Source: https://hai.stanford.edu/ai-index/2026-ai-index-report/technical-performance, 2026
- Status: confirmed
- Grades:
 - 2026-08-04: confirmed 13 months early, independent leaderboards show frontier models past 50% on HLE (Claude Fable 5 at 53.3% and Claude Opus 5 at 52.6%) (source: https://artificialanalysis.ai/evaluations/humanitys-last-exam, Aug 2026)

### intelligence-2026-07-03
- Claim: An independent, third-party evaluation body (not lab-funded) becomes a cited standard in at least one procurement framework or statute by mid-2027.
- Horizon: 0–12 months (logged 2026-07, resolve by 2027-09)
- Source: https://kili-technology.com/blog/ai-benchmarks-guide-the-top-evaluations-in-2026-and-why-theyre-not-enough, 2026
- Status: decayed
- Grades:
 - 2026-08-04: decayed, US procurement evaluation is consolidating inside government rather than around an independent third party, with EO 14409 (Jun 2026) creating a classified benchmarking process under the NSA director and halting CAISI's public model-evaluation reporting, while GSA's proposed AI clause reserves government self-assessment against its own benchmarks (source: https://www.budd.senate.gov/2026/06/30/budd-calls-for-caisi-to-resume-publishing-research-on-frontier-ai-models/, Jun 2026)

### intelligence-2026-02-01
- Claim: Bounded AI-assisted workflows expand with stronger pre-deployment control checks in higher-impact contexts.
- Horizon: 0–12 months (logged 2026-02, resolve by 2027-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: confirmed
- Grades:
 - 2026-07: confirmed, 80.9% of technical teams past planning into agent testing/deployment with productized control patterns, though containment controls (37-40%) lag adoption; claim vague enough to be near-unfalsifiable (source: https://www.okta.com/newsroom/articles/ai-agents-at-work-2026-agentic-enterprise-security/, 2026)

### intelligence-2026-02-02
- Claim: Governance and legal teams gain earlier authority in implementation and procurement decisions.
- Horizon: 0–12 months (logged 2026-02, resolve by 2027-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: confirmed
- Grades:
 - 2026-07: confirmed, procurement routinely requires governance evidence and audit rights; 77% of orgs building formal AI governance programs; same vagueness caveat (source: https://prefactor.tech/learn/ai-governance-compliance-statistics, 2026)

### intelligence-2026-08-01
- Claim: A model exceeds 60% on the official ARC Prize ARC-AGI-3 leaderboard by 2027-06.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-06)
- Source: https://arcprize.org/results/anthropic-claude-opus-5, Jul 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-09-25: confirmed, ARC Prize verified GPT-6 Astra at 62.7% on ARC-AGI-3 Semi-Private under its Standard harness (99.9% under the Provider Adapter harness), published 3 Sep 2026 (source: https://arcprize.org/blog/astra, Sep 2026)

### intelligence-2026-08-05
- Claim: ARC Prize publishes an ARC-AGI-3 result for a SpaceXAI Grok-family model first released on or after 2026-08-12, on its verified leaderboard at arcprize.org (reasoning-systems track), by 2027-01.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-01)
- Source: https://benchlm.ai/benchmarks/arcagi3, Aug 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-09-25: confirmed, ARC Prize lists a verified ARC-AGI-3 Semi-Private result of 2.11% (XHigh) for Grok 4.6, released 12 Aug 2026, though ARC Prize dates the row 11 Aug 2026 and its publication date could not be independently established (source: https://arcprize.org/results/xai-grok-4-6, Sep 2026)

### intelligence-2026-08-06
- Claim: Artificial Analysis reports an Intelligence Index score of 64 or higher for at least one model on artificialanalysis.ai/leaderboards/models, in any reasoning configuration, by 2027-01. The verified maximum on 2026-08-13 is 63 (Claude Opus 5, max and xhigh).
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-01)
- Source: https://artificialanalysis.ai/leaderboards/models, Aug 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-09-25: confirmed, Artificial Analysis reported Claude Fable 5.1 (max) at 66 and (xhigh) at 65 on 1 Sep 2026, before rebasing the index to v4.2 (4 Sep) and v4.3 (7 Sep), under which the leaderboard maximum is now 58 (source: https://artificialanalysis.ai/articles/claude-fable-5-1, Sep 2026)

### intelligence-2026-08-04
- Claim: The European AI Office takes its first publicly reported formal enforcement step against a named GPAI provider (a Commission-decision request for information, a compelled model evaluation, or an opened proceeding) by 2027-05.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-05)
- Source: https://www.wsgr.com/en/insights/eu-ai-act-enforcement-phase-begins.html, Aug 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-09-25: open, no formal AI Act enforcement step against a named GPAI provider has been reported; the 31 Aug 2026 designation of ChatGPT is under the Digital Services Act, not the AI Act, and the AI Board's 17 Sep 2026 meeting named no provider (source: https://digital-strategy.ec.europa.eu/en/news/ai-board-holds-its-ninth-meeting, Sep 2026)
  - 2026-10-02: open, near-miss found that the 25 Sep grade missed: the AI Office issued its first formal AI Act requests for information to GPAI providers on 29 Aug 2026 (more than 30 providers), but the Commission has not publicly named any recipient and law-firm analysis describes them as information requests, not a Commission decision; press reports (Euractiv, via secondary coverage) name OpenAI, Anthropic and Google, yet Euractiv could not be opened and no company or Commission confirmation was found, so the claim's named-provider and decision wording is not clearly met (source checked: https://www.matheson.com/insights/the-european-commissions-first-use-of-ai-act-enforcement-powers/, Sep 2026)
  - 2026-12-07: confirmed, AI Office Article 91 requests for information went to 30+ GPAI providers on 29 Aug 2026, and on 25 Nov 2026 Commission spokesperson Regnier publicly confirmed that OpenAI and Anthropic each received and answered two such requests; the sources do not say whether these were issued by formal decision, so this is a generous reading of the claim's wording. (source: https://ppc.land/eu-needed-2-requests-to-get-ai-incident-answers-from-openai-and-anthropic/, Nov 2026)

### intelligence-2026-08-07
- Claim: METR publishes an updated task-completion time-horizon measurement at metr.org/time-horizons/ that includes at least one model first released on or after 2026-06-01, by 2027-02. The page has been dated 8 May 2026 since before the June and July 2026 model wave.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-02)
- Source: https://metr.org/time-horizons/, May 2026
- Status: decayed
- Grades:
  - none yet
  - 2026-09-25: open, metr.org/time-horizons/ is still marked last updated 8 May 2026 with no post-June model; METR published a predeployment summary of Claude Opus 5.5 on 22 Sep 2026 on its blog but it gives no time-horizon figure (source: https://metr.org/blog/2026-09-22-claude-opus-5-5/, Sep 2026)
  - 2026-10-02: open, metr.org/time-horizons/ still reads last updated 8 May 2026 with Claude Mythos Preview as the newest model, and no post-June model has been added
  - 2026-12-07: decayed, metr.org/time-horizons/ now reads last updated 8 Sep 2026, says it is 'no longer actively updated', and its newest model is still Claude Mythos Preview from 8 May 2026, so the page is unlikely to add a post-June model (METR could still publish elsewhere, which would not satisfy the claim's URL). (source: https://metr.org/time-horizons/, Dec 2026)

### intelligence-2026-09-01
- Claim: ARC Prize publishes an "ARC Prize Verified" ARC-AGI-3 Semi-Private score of 80% or higher under its Standard harness (not the Provider Adapter harness) for any model, on arcprize.org, by 2027-03. Verified Standard-harness maximum on 2026-09-25: 62.7% (GPT-6 Astra).
- Horizon: 0–12 months (logged 2026-09, resolve by 2027-03)
- Source: https://arcprize.org/blog/astra, Sep 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-10-02: open, ARC Prize verified GPT-6.1 Sol on 29 Sep 2026 at 52.7% under the Standard harness (max reasoning) and 96.4% under the Provider Adapter harness, so the Standard-harness maximum is still 62.7% (GPT-6 Astra), below the 80% threshold (source checked: https://arcprize.org/results/openai-gpt-6-1-sol, Sep 2026)
  - 2026-12-07: confirmed, The ARC Prize results page for Claude Fable 5.2 shows the ARC Prize Verified badge and 81.2% on ARC-AGI-3 under the Standard harness (XHigh), dated 9 Nov 2026. (source: https://arcprize.org/results/anthropic-claude-fable-5-2, Nov 2026)

### intelligence-2026-09-03
- Claim: Google or Google DeepMind publishes, through an official Google or DeepMind channel (blog, report, or executive statement carried by two reputable outlets), a quantified measure of how much of its own AI R&D is performed or led by AI systems (a percentage, an agent-to-human effort ratio, or an automation-level share), by 2027-03. OpenAI (6 Sep 2026) and Anthropic (Sep 2026) have published such measures; no Google figure was found on 2026-09-25.
- Horizon: 0–12 months (logged 2026-09, resolve by 2027-03)
- Source: https://www.unite.ai/anthropic-says-claude-leads-26-of-its-ai-research-and-development/, Sep 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-10-02: open, no Google or DeepMind quantified AI-R&D-by-AI measure found; Gemini 4 Argon coverage (30 Sep 2026) and August leadership-reshuffle coverage contain none (Google blog pages not exhaustively checked)
  - 2026-12-07: confirmed, Google DeepMind's Gemini 4 Argon Safety & Security Report (14-15 Oct 2026) quantified AI's role in its ML R&D, including over 75% of production code AI-written and fully delegated pull requests rising from 7.5% to 11.9%; I saw this via Decrypt and other outlets, not the report itself, and it is a code-based measure rather than a share of all R&D. (source: https://decrypt.co/381061/google-deepmind-ai-isnt-building-itself-writes-most-code, Oct 2026)

### intelligence-2026-10-01
- Claim: Artificial Analysis lists a model from a developer other than Anthropic with an Intelligence Index score strictly higher than the best Anthropic model's score, as the top entry on artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index, by 2026-12.
- Horizon: 0–12 months (logged 2026-10, resolve by 2026-12)
- Source: https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index, Oct 2026
- Status: confirmed
- Grades:
  - none yet
 - 2026-12-07: confirmed, After the Index v5 launch on 27 Oct 2026, Artificial Analysis ranked Google's Gemini 4 Carbon first at 59 versus Claude Opus 5.5 at 58, as reported by OfficeChai and The Batch (I could not open the leaderboard itself), though Claude Fable 5.2 (65) has since retaken the top. (source: https://officechai.com/ai/googles-gemini-4-carbon-tops-artificial-analysis-intelligence-index-becomes-top-ai-model-in-the-world/, Oct 2026)

### intelligence-2026-10-02
- Claim: ARC Prize publishes a verified ARC-AGI-3 result for a Google Gemini 4 family model (for example Gemini 4 Argon) on arcprize.org, by 2027-01.
- Horizon: 0–12 months (logged 2026-10, resolve by 2027-01)
- Source: https://neuraltrust.ai/blog/gemini-4-argon, Sep 2026
- Status: confirmed
- Grades:
  - none yet
 - 2026-12-07: confirmed, The ARC Prize results page for Gemini 4 Argon shows the ARC Prize Verified badge, dated 13 Oct 2026, with a 49.8% Standard-harness score and 97.5% Provider Adapter score on ARC-AGI-3; Gemini 4 Carbon was also verified on 10 Nov. (source: https://arcprize.org/results/google-gemini-4-argon, Oct 2026)

### intelligence-2026-10-03
- Claim: Artificial Analysis publishes an article announcing a release named "Intelligence Index v5" (the full v5, not v4.x), on artificialanalysis.ai, by 2026-12.
- Horizon: 0–12 months (logged 2026-10, resolve by 2026-12)
- Source: https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v4-3, Sep 2026
- Status: confirmed
- Grades:
  - none yet
 - 2026-12-07: confirmed, Artificial Analysis published the article 'Artificial Analysis Intelligence Index v5' dated 27 Oct 2026 on artificialanalysis.ai, and the article does not say it was pre-announced. (source: https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5, Oct 2026)

### intelligence-2026-10-04
- Claim: Mirendil announces, or two reputable outlets report as completed, a funding round of at least $1B, by 2026-12.
- Horizon: 0–12 months (logged 2026-10, resolve by 2026-12)
- Source: https://aiweekly.co/alerts/ex-anthropic-duos-self-improving-ai-startup-mirendil-in-talks-for-1b-round-at, Sep 2026
- Status: confirmed
- Grades:
  - none yet
 - 2026-12-07: confirmed, Mirendil announced a $1B Series A on 12 Nov 2026, led by Kleiner Perkins and Clearlake Capital, and multiple outlets carried it. (source: https://unite.ai/mirendil-raises-1b-series-a-to-bring-frontier-ai-r-and-d-to-more-teams, Nov 2026)
