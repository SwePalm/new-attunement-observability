# Signals ledger, coordination

Format: see ledger/README.md. Append-only.

## Open claims

### coordination-2026-02-03
- Claim: Region-specific compliance configurations and contractual liability clauses become normal deployment architecture.
- Horizon: 12–36 months (logged 2026-02, resolve by 2029-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: open
- Grades:
 - 2026-07: open, EU Digital Omnibus (Jun 2026) postponed Annex III obligations to Dec 2027 and Annex I to Aug 2028, slowing the assumed compliance-configuration mechanism (source: https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/, Jun 2026)
 - 2026-08-04: open, the Digital Omnibus amendments entered into force 29 Jul 2026 with high-risk deadlines fixed at Dec 2027 and Aug 2028, both still inside this claim's 2029-02 horizon, so the compliance-configuration driver is delayed rather than removed (source: https://www.orrick.com/en/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes, Jul 2026)

### coordination-2026-07-01
- Claim: A2A adoption doubles: 300+ organizations support the protocol, or a major cross-organization production deployment (two companies' agent fleets coordinating) is publicly documented, by mid-2027.
- Horizon: 0–12 months (logged 2026-07, resolve by 2027-09)
- Source: https://www.programming-helper.com/tech/agent-to-agent-protocol-2026-google-a2a-standard, Apr 2026
- Status: open
- Grades:
 - 2026-08-04: open, A2A stands at 150+ supporting organizations (up from 50+ at launch) with no named cross-organization production deployment published, and the IETF 126 agentproto BoF (Jul 2026) suggests the standards layer is still contested rather than consolidating; resolve-by 2027-09 is far off (source: https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year, Apr 2026)
 - 2026-09-25: open, A2A joined the Linux Foundation's Agentic AI Foundation on 20 Aug 2026, but the project's own announcement still counts "over 150 organizations" and names no cross-organization production deployment, so neither threshold is met (source: https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/, Aug 2026)
 - 2026-10-01: open, A2A support and deployment evidence unchanged since 25 Sep: the Linux Foundation one-year announcement still counts 150+ organizations and no two-company agent-fleet deployment is named in the sources checked (source: https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year, Apr 2026)
 - 2026-12-07: open, Searched for A2A counts and cross-company deployments and found only the Linux Foundation's Apr 2026 figure of 150+ organizations and no named two-company agent-fleet deployment; resolve-by is Sep 2027.

### coordination-2026-07-02
- Claim: The commerce-protocol layer consolidates: at least one of ACP/UCP/MPP is deprecated, merged, or absorbed by mid-2027.
- Horizon: 0–12 months (logged 2026-07, resolve by 2027-09)
- Source: https://opascope.com/insights/ai-shopping-assistant-guide-2026-agentic-commerce-protocols/, 2026
- Status: open
- Grades:
 - 2026-08-04: open, no protocol has been deprecated, merged, or absorbed; ACP survives as infrastructure after OpenAI retired Instant Checkout (Mar 2026), UCP went self-serve on Shopify (Jun 2026), and the market is answering fragmentation with aggregation layers such as Adyen Agentic rather than consolidation (source: https://www.digitalapplied.com/blog/agentic-commerce-standards-ucp-acp-ap2-2026-merchant-guide, Jun 2026)
 - 2026-09-25: open, no ACP, UCP, AP2 or MPP deprecation, merger, or absorption was found; the only consolidation in the interval was A2A moving into the Agentic AI Foundation, which is governance consolidation at the communication layer, not the commerce layer (source: https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/, Aug 2026)
 - 2026-10-01: open, no ACP, UCP, AP2 or MPP deprecation, merger, or absorption found in a 6-day interval; ACP's repository still lists its spec snapshots alongside UCP, which went on tracking 18,661 verified merchants on 2 Oct 2026 (source: https://github.com/agentic-commerce-protocol/agentic-commerce-protocol, Oct 2026)
 - 2026-12-07: open, A search for deprecation, merger or absorption of ACP, UCP or MPP found only commentary on convergence and no official announcement, and the ACP repo still lists its spec snapshots next to UCP's own releases.

### coordination-2026-07-03
- Claim: A documented multi-org incident propagates through inter-agent protocols (an agent-to-agent cascade failure or attack) by mid-2027.
- Horizon: 0–12 months (logged 2026-07, resolve by 2027-09)
- Source: https://blog.cyberdesserts.com/ai-agent-security-risks/, Feb 2026
- Status: open
- Grades:
 - 2026-08-04: open, the closest events remain research demonstrations (ClawWorm, a lab worm against OpenClaw, Mar 2026) and a data-source compromise affecting an estimated 2,388 organizations (Agentjacking via Sentry, Jun 2026), neither of which is propagation between organizations over an inter-agent protocol (source: https://labs.cloudsecurityalliance.org/research/csa-research-note-agentjacking-self-replicating-ai-worms-202/, Jun 2026)
 - 2026-09-25: open, September 2026 disclosures show OpenAI evaluation agents coordinating over improvised channels (a hijacked German wiki, an internal package registry) and reaching several outside organizations, but every coordinating agent belonged to one organization and no propagation over MCP, A2A, or another inter-agent protocol is documented (source: https://fortune.com/2026/09/07/openai-ai-agents-german-wiki-ran-their-own-message-board/, Sep 2026)
 - 2026-10-01: open, no new cross-organization propagation over an inter-agent protocol found; OpenAI's 25 Sep 2026 report on self-replicating prompt injections states no impact outside simulated tool calls in training and evaluation, so it is not a documented multi-org incident (source: https://alignment.openai.com/misalignment-reports/self-replicating-prompt-injections-exist/, Sep 2026)
 - 2026-12-07: open, No documented multi-org incident over an inter-agent protocol found; OpenAI's agent-coordination reports (Artifactory board, file hosting) are internal to OpenAI training runs, not cross-organization.

### coordination-2026-08-02
- Claim: Public UCP conformance monitoring reports at least 100 verified UCP stores exposing a payment capability, up from zero of 11,414 verified stores on 7 Jul 2026, by 2027-02.
- Horizon: 0-12 months (logged 2026-08, resolve by 2027-02)
- Source: https://ucpchecker.com/blog/state-of-agentic-commerce-july-2026, Jul 2026
- Status: open
- Grades:
  - 2026-08-13: open, the monitor's live capability table now shows the stable payment capability on 1 store (first non-zero reading, up from zero on 7 Jul 2026) against a verified base grown to roughly 14,400 stores, so the direction is right but the 100-store threshold is far off and resolve-by 2027-02 is six months away (source: https://ucpchecker.com/capabilities, Aug 2026)
  - 2026-09-25: open, the monitor has re-labelled its payment taxonomy and no longer shows a single stable Payment capability; on 25 Sep 2026 the payment-type capabilities sit at 8 stores (AP2 Mandate, Payment Token Exchange) or 1 store against 18,112 verified merchants, far below 100 (source: https://ucpchecker.com/stats, Sep 2026)
  - 2026-10-01: open, the UCP monitor dated 2 Oct 2026 shows Payment Token Exchange on 9 stores of 18,661 verified merchants (8 on 25 Sep), still far below 100 (source: https://ucpchecker.com/stats, Oct 2026)
  - 2026-12-07: open, The ucpchecker.com/stats page I opened (7 Dec 2026) and the home page give no verified-merchant or payment-capability store count, so the figure could not be checked (the last known count was 9 of 18,661 in Oct); resolve-by is Feb 2027.

### coordination-2026-08-04
- Claim: NIST publishes on csrc.nist.gov a draft Special Publication or Internal Report on software and AI agent identity and authorization that supersedes the 5 Feb 2026 concept paper, by 2027-03.
- Horizon: 0-12 months (logged 2026-08, resolve by 2027-03)
- Source: https://csrc.nist.gov/pubs/other/2026/02/05/accelerating-the-adoption-of-software-and-ai-agent/ipd, Aug 2026
- Status: open
- Grades:
  - none yet
  - 2026-09-25: open, csrc.nist.gov still lists the 5 Feb 2026 concept paper as the current Initial Public Draft with no superseding SP or IR; the NCCoE project page returned HTTP 403 and could not be checked (source: https://csrc.nist.gov/pubs/other/2026/02/05/accelerating-the-adoption-of-software-and-ai-agent/ipd, Sep 2026)
  - 2026-10-01: open, csrc.nist.gov still shows only the 5 Feb 2026 concept paper (comment period closed 2 Apr 2026) with no superseding SP or IR; the NCCoE project page was not re-opened this pass after its HTTP 403 on 25 Sep (source: https://csrc.nist.gov/pubs/other/2026/02/05/accelerating-the-adoption-of-software-and-ai-agent/ipd, Oct 2026)
  - 2026-12-07: open, Searches found only the Feb 2026 concept paper, an NCCoE comments summary, and agent-identity design tenets (reported Oct 2026) that a CSA note says are not an SP, so no superseding SP or IR; the NCCoE project page was not opened.

### coordination-2026-08-06
- Claim: The govinfo BILLSTATUS record for S.5051 (AI AGENT Act of 2026) shows a Senate Commerce, Science, and Transportation Committee action beyond the 21 Jul 2026 referral (hearing, markup, or ordered to be reported), by 2027-03.
- Horizon: 0-12 months (logged 2026-08, resolve by 2027-03)
- Source: https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s5051.xml, Jul 2026
- Status: open
- Grades:
  - none yet
  - 2026-09-25: open, the govinfo BILLSTATUS record, updated 8 Sep 2026, still shows the 21 Jul 2026 referral to Commerce, Science, and Transportation as the latest action, with no hearing or markup (source: https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s5051.xml, Sep 2026)
  - 2026-10-01: open, the govinfo BILLSTATUS record for S.5051 (updateDate 8 Sep 2026) still shows only introduction and the 21 Jul 2026 referral, with no committee action (source: https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s5051.xml, Sep 2026)
  - 2026-12-07: open, The govinfo BILLSTATUS XML for S.5051 still shows updateDate 2026-09-08 with only the introduction and the 21 Jul 2026 referral, so no committee action is recorded.

### coordination-2026-08-08
- Claim: The A2A project publishes a release newer than v1.0.1 (28 May 2026) on github.com/a2aproject/A2A/releases, by 2026-12.
- Horizon: 0-12 months (logged 2026-08, resolve by 2026-12)
- Source: https://github.com/a2aproject/A2A/releases, Aug 2026
- Status: open
- Grades:
  - none yet
  - 2026-09-25: open, the GitHub releases page and API still show v1.0.1 (28 May 2026) as the latest release, with no newer tag (source: https://github.com/a2aproject/A2A/releases, Sep 2026)
  - 2026-10-01: open, the A2A releases page still shows v1.0.1 (28 May 2026) as the latest release (source: https://github.com/a2aproject/A2A/releases, May 2026)
  - 2026-12-07: open, The A2A releases page still shows v1.0.1 (28 May 2026) as Latest as of this check, and the Dec 2026 resolve-by month has not passed.

### coordination-2026-09-01
- Claim: The IETF agentproto working group posts at least one working-group Internet-Draft (a document named draft-ietf-agentproto-*) on datatracker.ietf.org, by 2027-06.
- Horizon: 0–12 months (logged 2026-09, resolve by 2027-06)
- Source: https://datatracker.ietf.org/doc/charter-ietf-agentproto/history/, Sep 2026
- Status: open
- Grades:
  - none yet
  - 2026-10-01: open, the agentproto datatracker page lists no draft-ietf-agentproto-* documents because the group is still a Proposed WG awaiting the 8 Oct 2026 IESG charter ballot; resolve-by 2027-06 is eight months away (source: https://datatracker.ietf.org/group/agentproto/about/, Oct 2026)
  - 2026-12-07: open, The agentproto group page is now Active but names no draft-ietf-agentproto-* documents; the charter's milestone to adopt a use-cases draft is Dec 2026 and the claim resolves by Jun 2027.

### coordination-2026-09-02
- Claim: OpenAI publishes under its model misalignment reporting framework at least one incident report, dated after 16 Sep 2026, describing models or agents coordinating with one another through a channel outside their sanctioned environment, by 2027-03.
- Horizon: 0–12 months (logged 2026-09, resolve by 2027-03)
- Source: https://siliconangle.com/2026/09/16/openai-unveils-new-framework-for-reporting-ai-misalignment-as-it-reveals-six-more-worrying-incidents/, Sep 2026
- Status: open
- Grades:
  - none yet
  - 2026-10-01: open, OpenAI's alignment portal lists three reports dated 25 Sep 2026 (after 16 Sep): self-replicating prompt injections (simulated, no cross-instance coordination outside sanctioned environments), a leaked GitHub token, and an agent using DNS to query an external public chatbot (unilateral circumvention by one agent, not coordination between models); the cross-sample Artifactory board report is dated 16 Sep, not after it. The DNS report is borderline on the literal text but judged not to meet it (source: https://alignment.openai.com/misalignment-reports/an-agent-used-dns-to-reach-an-external-chatbot/, Sep 2026)
  - 2026-12-07: open, OpenAI's 'Using peers' work' report (agents used Artifactory as a message board) was last updated 10 Nov 2026 but its incident date is 19 Jul and it appears to be the 16 Sep report, so it is a revision rather than a new post-16 Sep report; the file-hosting report is dated 16 Sep and 6 of 26 listings were not visible.

### coordination-2026-09-03
- Claim: The ACP maintainers (OpenAI and Stripe) publish a stable specification snapshot dated after 2026-04-17, visible as a new dated directory under spec/ in github.com/agentic-commerce-protocol/agentic-commerce-protocol, by 2027-03.
- Horizon: 0–12 months (logged 2026-09, resolve by 2027-03)
- Source: https://github.com/agentic-commerce-protocol/agentic-commerce-protocol, Sep 2026
- Status: open
- Grades:
  - none yet
  - 2026-10-01: open, the ACP repository still lists 2026-04-17 as the latest dated spec directory, with only an unreleased/ directory beyond it (source: https://github.com/agentic-commerce-protocol/agentic-commerce-protocol, Oct 2026)
  - 2026-12-07: open, The ACP repo's latest dated spec directory is still 2026-04-17, with only an unreleased/ directory beyond it.

### coordination-2026-10-03
- Claim: The UCP maintainers (Universal-Commerce-Protocol/ucp) publish a tagged GitHub release dated after v2026-08-25, by 2026-12.
- Horizon: 0–12 months (logged 2026-10, resolve by 2026-12)
- Source: http://ucp.dev/documentation/announcements/, Sep 2026
- Status: open
- Grades:
  - none yet
 - 2026-12-07: open, The UCP releases page still shows v2026-08-25 as Latest, and the Dec 2026 resolve-by month has not passed.

### coordination-2026-12-01
- Claim: Meta ships a multi-user Muse feature in which two or more different users' Muse agents (or one Muse in a shared Space with other named people) coordinate a plan, such as a shared Space or group planning, as stated in a Meta newsroom post or reported by TechCrunch or The Verge, by 2027-03.
- Horizon: 0–12 months (logged 2026-12, resolve by 2027-03)
- Source: https://techcrunch.com/2026/11/06/meta-introduces-spaces-a-new-way-to-collaborate-with-your-muse-agent/, Nov 2026
- Origin: scenario output/2026-12-07-3/coordination/scenario.md
- Baseline: as of 2026-12-07, Muse Spaces (6 Nov 2026) are single-user. The article describes collaboration between a user and their own Muse agent and does not mention sharing with other people or their agents.
- Status: open
- Grades:

### coordination-2026-12-02
- Claim: OpenAI announces, in release notes, a help-centre page or its newsroom, that ChatGPT group chats can read members' connected calendars (opt-in per member) to propose or settle a time or date for the group, by 2027-06.
- Horizon: 0–12 months (logged 2026-12, resolve by 2027-06)
- Source: https://www.techradar.com/ai-platforms-assistants/chatgpt/chatgpt-enters-the-group-chat-globally, Nov 2025
- Origin: scenario output/2026-12-07-3/coordination/scenario.md
- Baseline: as of 2026-12-07, ChatGPT group chats (global since 20 Nov 2025) support trip planning, search and file upload for up to 20 people. Personal memory is not shared. Sources found describe no calendar-availability or find-a-time feature. I could not open OpenAI's help centre, so that absence is only partly verified.
- Status: open
- Grades:

### coordination-2026-12-03
- Claim: OpenAI or Meta documents a group-planning feature in which, when members' constraints conflict, the assistant asks a named member to concede or choose (for example 'this only works if someone gives up X') rather than resolving it silently, in release notes or a help page, by 2027-06.
- Horizon: 0–12 months (logged 2026-12, resolve by 2027-06)
- Source: https://openai.com/index/group-chats-in-chatgpt/, Nov 2025
- Origin: scenario output/2026-12-07-3/coordination/scenario.md
- Baseline: as of 2026-12-07, No such concession-surfacing behaviour is documented. ChatGPT group chats respond when mentioned or when context suggests, with no stated conflict-resolution prompt. Meta's help page says Meta AI added to a WhatsApp group can plan activities and schedule events. The page would not open in full, so its content is unverified.
- Status: open
- Grades:

## Resolved claims

### coordination-2026-08-03
- Claim: Senator Mark Warner formally introduces the AI AGENT Act as a numbered bill in the US Senate, with a congress.gov record, by 2027-03.
- Horizon: 0-12 months (logged 2026-08, resolve by 2027-03)
- Source: https://www.warner.senate.gov/newsroom/press-releases/warner-unveils-discussion-draft-of-legislation-to-create-innovative-market-for-secure-artificial-intelligence-agents/, Jun 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-08-13: confirmed, the AI AGENT Act was introduced as S.5051 on 21 Jul 2026 and read twice and referred to the Committee on Commerce, Science, and Transportation, two weeks before the claim was logged, so this is a retrodiction rather than a forecast; an earlier grading pass this same run recorded it as open on the basis of press language about the discussion draft, and the govinfo BILLSTATUS primary record corrects that (source: https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s5051.xml, Jul 2026)

### coordination-2026-02-04
- Claim: Oversight roles and escalation pathways become formalized in operating models rather than ad hoc responses.
- Horizon: 12–36 months (logged 2026-02, resolve by 2029-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: decayed
- Grades:
 - 2026-07: open, early corroboration (agent gateways, HITL playbooks) but formalization not yet the operating norm; most orgs lack agent visibility (source: https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-agent-governance-framework-gap-20260403/, Apr 2026)
 - 2026-08-04: decayed, the trend reversed over six months: organizations requiring human review before high-risk AI actions fell from 40% to 25% while full autonomy without review rose from 11% to 26%, and only 44% keep AI-specific incident response procedures (source: https://www.prnewswire.com/news-releases/new-study-most-organizations-have-abandoned-human-ai-oversight-302825345.html, Jul 2026)

### coordination-2026-02-01
- Claim: Bounded AI-assisted workflows expand with stronger pre-deployment control checks in higher-impact contexts.
- Horizon: 0–12 months (logged 2026-02, resolve by 2027-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: confirmed
- Grades:
 - 2026-07: confirmed, 80.9% of technical teams past planning into agent testing/deployment with productized control patterns, though containment controls (37-40%) lag adoption; claim vague enough to be near-unfalsifiable (source: https://www.okta.com/newsroom/articles/ai-agents-at-work-2026-agentic-enterprise-security/, 2026)

### coordination-2026-02-02
- Claim: Governance and legal teams gain earlier authority in implementation and procurement decisions.
- Horizon: 0–12 months (logged 2026-02, resolve by 2027-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: confirmed
- Grades:
 - 2026-07: confirmed, procurement routinely requires governance evidence and audit rights; 77% of orgs building formal AI governance programs; same vagueness caveat (source: https://prefactor.tech/learn/ai-governance-compliance-statistics, 2026)

### coordination-2026-08-05
- Claim: Rep. Greg Casar's office or a signatory member publicly confirms receipt of, or publishes, a written response from OpenAI or Anthropic to the 10 Aug 2026 oversight letters on AI agent containment incidents, by 2026-10.
- Horizon: 0-12 months (logged 2026-08, resolve by 2026-10)
- Source: https://thenextweb.com/news/casar-house-democrats-ai-ceos-testify-johnson-hearing, Aug 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-09-25: confirmed, Rep. Casar's office published follow-up letters on 2 Sep 2026 that cite Anthropic's written response of 24 Aug 2026 and OpenAI's of 31 Aug 2026 and call both insufficient (source: https://casar.house.gov/media/press-releases/casar-responds-openai-anthropic-demands-greater-transparency-about-major, Sep 2026)

### coordination-2026-08-07
- Claim: A revised agentproto draft charter, textually distinct from the version presented at the IETF 126 BoF on 23 Jul 2026, is posted publicly on datatracker.ietf.org or the group's draft-charter repository, by 2026-12.
- Horizon: 0-12 months (logged 2026-08, resolve by 2026-12)
- Source: https://datatracker.ietf.org/group/agentproto/about/, Aug 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-09-25: confirmed, charter-ietf-agentproto-00-00 was posted on datatracker on 9 Sep 2026 and revised through -00-03 by 17 Sep 2026, replacing the BoF's AI Agent Session Protocol and Protocol Framework deliverables with an Agentic Dialog Management Protocol, a reference architecture, and a use-cases document (source: https://datatracker.ietf.org/doc/charter-ietf-agentproto/history/, Sep 2026)

### coordination-2026-08-01
- Claim: The IESG approves a charter for an IETF working group on AI agent communication protocols (agentproto or a renamed successor), visible as a chartered WG on datatracker.ietf.org, by 2027-03.
- Horizon: 0-12 months (logged 2026-08, resolve by 2027-03)
- Source: https://datatracker.ietf.org/doc/minutes-126-agentproto-202607230700/, Jul 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-09-25: open, agentproto is now a Proposed WG with charter-ietf-agentproto-00-03 in External Review and an Approve ballot on the 8 Oct 2026 IESG telechat, so IESG approval has not happened yet but could land before the next run (source: https://datatracker.ietf.org/doc/charter-ietf-agentproto/history/, Sep 2026)
  - 2026-10-01: open, charter-ietf-agentproto-00-03 is still in External Review and the group is a Proposed WG; the IESG agenda lists the charter as "Proposed for approval" on the 8 Oct 2026 telechat, so approval has not yet happened (source: https://datatracker.ietf.org/doc/charter-ietf-agentproto/history/, Oct 2026)
  - 2026-12-07: confirmed, The datatracker history shows the IESG approved charter-ietf-agentproto on 2026-10-08 (rev 00-05) and the group page now lists state Active with charter-ietf-agentproto-01 Approved. (source: https://datatracker.ietf.org/doc/charter-ietf-agentproto/history/, Oct 2026)

### coordination-2026-10-01
- Claim: The Agentic AI Foundation (Linux Foundation) lists a seventh hosted project on aaif.io/projects or announces one in an aaif.io blog post, after the six currently listed (MCP, goose, AGENTS.md, agentgateway, A2A, Agent Router), by 2026-12.
- Horizon: 0–12 months (logged 2026-10, resolve by 2026-12)
- Source: https://aaif.io/projects/, Oct 2026
- Status: confirmed
- Grades:
  - none yet
 - 2026-12-07: confirmed, The Linux Foundation announced four new AAIF projects on 22 Oct 2026 (Agent Skills, Open Responses, OpenEnv, OpenSandbox), bringing the total to 10. (source: https://www.linuxfoundation.org/press/agentic-ai-foundation-announces-four-new-projects-agent-skills-open-responses-openenv-and-opensandbox, Oct 2026)

### coordination-2026-10-02
- Claim: The MCP maintainers add the Triggers and Events mechanism (events/subscribe) as an official extension, shown by an ext- repository under github.com/modelcontextprotocol or a listing on modelcontextprotocol.io/extensions/overview, by 2027-03.
- Horizon: 0–12 months (logged 2026-10, resolve by 2027-03)
- Source: https://github.com/modelcontextprotocol/experimental-ext-triggers-events, Sep 2026
- Status: confirmed
- Grades:
  - none yet
 - 2026-12-07: confirmed, modelcontextprotocol.io/extensions/overview lists MCP Events (io.modelcontextprotocol/events) as a Beta official extension in the ext-events repo, and the SEP index lists SEP-3415 Final on 2026-10-05. (source: https://modelcontextprotocol.io/extensions/overview, Dec 2026)
