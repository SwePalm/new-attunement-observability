# Signals ledger, memory

Format: see ledger/README.md. Append-only.

## Open claims

### memory-2026-02-03
- Claim: Region-specific compliance configurations and contractual liability clauses become normal deployment architecture.
- Horizon: 12–36 months (logged 2026-02, resolve by 2029-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: open
- Grades:
 - 2026-07: open, EU Digital Omnibus (Jun 2026) postponed Annex III obligations to Dec 2027 and Annex I to Aug 2028, slowing the assumed compliance-configuration mechanism (source: https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/, Jun 2026)
 - 2026-08-04: open, v1 seeded boilerplate retired from delta reporting per CLAUDE.md and status-noted only; EU AI Act Article 50 transparency duties became applicable on 2 Aug 2026 while Annex III high-risk duties stay deferred to Dec 2027, so region-specific configuration pressure is real but partial, and the 2029-02 horizon is far from resolution (source: https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act, Aug 2026)

### memory-2026-02-04
- Claim: Oversight roles and escalation pathways become formalized in operating models rather than ad hoc responses.
- Horizon: 12–36 months (logged 2026-02, resolve by 2029-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: open
- Grades:
 - 2026-07: open, early corroboration (agent gateways, HITL playbooks) but formalization not yet the operating norm; most orgs lack agent visibility (source: https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-agent-governance-framework-gap-20260403/, Apr 2026)
 - 2026-08-04: open, v1 seeded boilerplate retired from delta reporting per CLAUDE.md and status-noted only; July 2026 practitioner analysis still finds most organisations have policies, committees and vendor reviews but not accountable roles, decision rights and escalation pathways as an operating model (source: https://govagentic.ai/insights/2026-07-16-ai-governance-operating-model, Jul 2026)

### memory-2026-07-01
- Claim: A data-protection authority (EU DPA or state AG) issues formal guidance or opens an inquiry specifically on persistent AI assistant memory by mid-2027.
- Horizon: 0–12 months (logged 2026-07, resolve by 2027-09)
- Source: https://lumichats.com/blog/chatgpt-memory-vs-claude-memory-vs-gemini-personal-intelligence-2026-which-ai-actually-knows-you, 2026
- Status: open
- Grades:
 - none yet
 - 2026-08-04: open, no EU DPA or state AG action naming persistent assistant memory as its subject; the closest instrument is the 42-state AG subpoena of OpenAI (12 Jun 2026) covering user data, retention, health data and minors in general terms, and no EDPB or national DPA memory-specific guidance has issued, with resolve-by 2027-09 still ahead (source: https://www.reuters.com/business/openai-under-investigation-by-coalition-state-attorneys-general-wsj-reports-2026-06-12/, Jun 2026)
 - 2026-09-25: open, re-checked EU DPA, EDPB, Garante and state AG channels for 13 Aug to 25 Sep 2026 and found no action naming persistent assistant memory as its subject; the 42-state AG subpoena of OpenAI (Jun 2026) remains general in scope and the Italian ChatGPT file has passed to the Irish DPC as lead authority after the Rome tribunal annulled the Garante fine (Mar 2026), resolve-by 2027-09 (source: https://www.cnbc.com/2026/06/12/openai-says-its-engaging-constructively-with-state-ags-.html, Jun 2026)
 - 2026-10-02: open, re-checked EU DPA, EDPB, Garante and state AG channels for 26 Sep to 2 Oct 2026 and found no new action; the nearest instrument is the CNIL and CIANum note on agentic AI (20 Jul 2026, within the claim's logging month), which treats persistent memory as one risk among several (purpose limitation, minimisation, storage limitation) and so is not guidance specifically on assistant memory, and the 42-state AG matter stays general; resolve-by 2027-09 (source: https://www.globalpolicywatch.com/2026/08/french-cnil-publishes-note-on-agentic-ai-and-data-protection/, Aug 2026; page itself returned 403 on the insideprivacy mirror, content taken from search snippets)
 - 2026-12-07: open, Standard searches for DPA/EDPB/AG guidance found only general chatbot guidance (Liechtenstein, AEPD, EDPS, Dutch AP) and nothing specific to persistent assistant memory; resolve-by 2027-09 not passed.

### memory-2026-07-03
- Claim: A documented incident where leaked or subpoenaed assistant memory data causes material harm to a named individual surfaces by mid-2027.
- Horizon: 0–12 months (logged 2026-07, resolve by 2027-09)
- Source: https://www.dume.ai/blog/top-10-ai-assistants-with-memory-in-2026, 2026
- Status: open
- Grades:
 - none yet
 - 2026-08-04: open, near misses but no match: the OpenMemory unauthenticated-memory-access CVEs and the MemGhost false-memory attack (Jul 2026) are vulnerabilities without a named victim, the Krafton Delaware opinion (Mar 2026) used chat logs rather than memory data and named no individual, and the Del Rosario case involved the memory feature working as designed rather than leaked or subpoenaed memory (source: https://thehackernews.com/2026/07/new-memghost-attack-plants-persistent.html, Jul 2026)
 - 2026-09-25: open, no documented case of leaked or subpoenaed assistant memory data harming a named individual surfaced; discovery and court-evidence coverage through Aug 2026 still concerns chat logs (the 20 million de-identified log order upheld 5 Jan 2026) rather than persistent memory entries, and no memory-layer vendor disclosed a breach, resolve-by 2027-09 (source: https://www.jdsupra.com/legalnews/when-chats-become-evidence-court-7484440/, Jan 2026)
 - 2026-10-02: open, no documented case of leaked or subpoenaed assistant memory data harming a named individual surfaced in a search for 25 Sep to 2 Oct 2026; the Alabama and 16-state AG actions against OpenAI concern the Hugging Face lab breach, not user memory, and no memory-layer vendor disclosed a breach, resolve-by 2027-09 (checked: web news search; no qualifying source to cite)
 - 2026-12-07: open, The Mem0 and Strands searches I ran surfaced only vulnerability disclosures, with no documented leak or subpoena of assistant memory harming a named person; no qualifying source.

### memory-2026-08-02
- Claim: OpenAI or Anthropic documents a deletion-propagation guarantee in official help documentation, stating that deleting a source conversation also deletes the memories derived from that conversation.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-06)
- Source: https://www.techtimes.com/articles/317840/20260605/chatgpt-memory-dreaming-update-openai-rewrites-personalization-engine-limits-audit-trail.htm, Jun 2026
- Status: open
- Grades:
  - none yet
  - 2026-09-25: open, counter-signal hardened: both named vendors now document the negation, Claude's help centre stating that when a conversation expires or is deleted related memory entries are not removed, and OpenAI's Memory FAQ stating that deleting a chat does not necessarily delete a saved memory created from it; no guarantee documented, but documentation can still change before 2027-06 (source: https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context, Sep 2026)
  - 2026-10-02: open, Claude's help centre still states that when a conversation expires or is deleted related memory entries are not removed, and OpenAI's help results still advise deleting both the saved memory and the source chat (OpenAI pages not opened, search snippets only, CAL-005); no guarantee documented, resolve-by 2027-06 (source: https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context, Oct 2026)
  - 2026-12-07: open, OpenAI help-center search results still say deleting a chat does not delete a saved memory made from it (search results only; page not opened), and Claude's help text was last seen saying the same; no guarantee documented.

### memory-2026-08-03
- Claim: The Model Context Protocol publishes a specification release dated after 2026-07-28 that adds a memory or persistent-state primitive, as a spec section or an officially listed extension covering agent memory storage, transfer, or provenance.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-05)
- Source: https://blog.modelcontextprotocol.io/posts/2026-07-28/, Jul 2026
- Status: open
- Grades:
  - none yet
  - 2026-09-25: open, no MCP specification release after 2026-07-28 (GitHub releases list checked), no memory or persistent-state extension among the org's ext- repositories, and the 22 Aug 2026 roadmap post omits memory entirely while restating that protocol-level sessions were removed so servers hold no state, a direction running against the claim (source: https://blog.modelcontextprotocol.io/posts/mcp-roadmap/, Aug 2026)
  - 2026-10-02: open, the MCP GitHub releases list still ends at 2026-07-28, the blog index shows nothing after the 22 Aug 2026 roadmap post, and no memory or persistent-state extension exists (source: https://blog.modelcontextprotocol.io/, Oct 2026)
  - 2026-12-07: open, The MCP GitHub releases page (opened) still lists 2026-07-28 as the latest stable release with nothing newer, and no memory extension appeared in searches. (source: https://github.com/modelcontextprotocol/modelcontextprotocol/releases, Dec 2026)

### memory-2026-08-04
- Claim: A named enterprise memory-layer vendor (Mem0, Letta, Zep, Supermemory, or Engram) publicly discloses a security incident involving unauthorised access to customer memory stores in a production or hosted deployment, or CISA adds a memory-layer component CVE to the Known Exploited Vulnerabilities catalog.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-06)
- Source: https://nvd.nist.gov/vuln/detail/CVE-2026-59705, Jul 2026
- Status: open
- Grades:
  - none yet
  - 2026-09-25: open, no memory-store security incident disclosed by Mem0, Letta, Zep, Supermemory or Engram, their GitHub advisory lists are empty for the window, and CISA KEV additions from 17 Aug to 25 Sep 2026 include no memory-layer component (the nearest AI-stack entries are MLflow, Ray and LiteLLM) (source: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json, Sep 2026)
  - 2026-10-02: open, GitHub advisory lists for mem0ai/mem0, getzep/zep and supermemoryai/supermemory are still empty via the API on 2026-10-02, and CISA KEV additions from 25 Sep to 2 Oct 2026 (Zammad, FortiMail, Cisco SD-WAN, Apple, Citrix, MikroTik, SharePoint, WordPress) include no memory-layer component (source: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json, Oct 2026)
  - 2026-12-07: open, Search found only Mem0 open-source CVEs (e.g. CVE-2026-31240 to 31245, CVE-2026-59705, unauthenticated API access) and no vendor-disclosed hosted incident or KEV addition for a memory-layer component.

### memory-2026-08-05
- Claim: Anthropic documents agent memory store content in the Claude Compliance API, as a retrieval or deletion endpoint covering memory stores or memory entries, in the platform compliance documentation or the platform release notes.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-02)
- Source: https://platform.claude.com/docs/en/manage-claude/compliance-content-data, Aug 2026
- Status: open
- Grades:
  - none yet
  - 2026-09-25: open, the Compliance API reference lists chats, files, generated files, projects, artifacts and local and remote session endpoints with no memory endpoint, and platform release notes through 24 Sep 2026 extend compliance coverage to Claude in Chrome, Claude Science and Office agent transcripts but not to memory stores (source: https://platform.claude.com/docs/en/api/compliance/apps, Sep 2026)
  - 2026-10-02: open, the Compliance Apps API reference has no memory endpoint (categories: chats, files, generated files, projects, artifacts, local and remote sessions), and platform release notes of 24 Sep 2026 extend compliance to Office agent sessions and strip file and artifact names from the Activity Feed, with no memory-store coverage (source: https://platform.claude.com/docs/en/release-notes/overview, Sep 2026)
  - 2026-12-07: open, Search of Compliance API docs and release notes shows sessions GA (26 Aug 2026) and 100 integrations (29 Sep 2026) but no memory-store endpoint.

### memory-2026-08-06
- Claim: AWS publishes a further GitHub security advisory for the strands-agents-tools package affecting one of its memory tools (agent_core_memory, mem0_memory, mongodb_memory or elasticsearch_memory).
- Horizon: 0–12 months (logged 2026-08, resolve by 2026-12)
- Source: https://github.com/strands-agents/tools/security/advisories, Aug 2026
- Status: open
- Grades:
  - none yet
  - 2026-09-25: open, one further strands-agents/tools advisory was published in the window (GHSA-qc8m-4887-8wwh, 25 Aug 2026) but it concerns the python_repl consent gate, not a memory tool, so the memory-scoped count stays at two with resolve-by 2026-12 (source: https://github.com/strands-agents/tools/security/advisories, Sep 2026)
  - 2026-10-02: open, no new strands-agents/tools advisory since GHSA-qc8m-4887-8wwh (25 Aug 2026, python_repl); the memory-scoped advisory (GHSA-mpxq-953j-42m4, 6 Aug 2026, memory tool namespace isolation) predates this pass, so the count stays unchanged with resolve-by 2026-12 (source: https://github.com/strands-agents/tools/security/advisories, Oct 2026)
  - 2026-12-07: open, The strands-agents/tools advisories page (opened) shows two later advisories (GHSA-qjx4-hg6g-2f34, environment tool, 28 Oct; GHSA-7856-jqx5-q7fv, http_request, 30 Nov), neither affecting a memory tool, so no new memory advisory yet; resolve-by 2026-12 has not passed. (source: https://github.com/strands-agents/tools/security/advisories, Dec 2026)

### memory-2026-08-07
- Claim: Letta (letta-ai/letta) or LangMem (langchain-ai/langmem) publishes a GitHub security advisory concerning unauthorised cross user, cross agent or cross tenant access to stored memory.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-02)
- Source: https://github.com/letta-ai/letta/security/advisories, Aug 2026
- Status: open
- Grades:
  - none yet
  - 2026-09-25: open, letta-ai/letta and langchain-ai/langmem still show zero published GitHub security advisories as queried through the GitHub API on 2026-09-25 (source: https://github.com/letta-ai/letta/security/advisories, Sep 2026)
  - 2026-10-02: open, letta-ai/letta and langchain-ai/langmem still show zero published security advisories via the GitHub API on 2026-10-02 (source: https://github.com/letta-ai/letta/security/advisories, Oct 2026)
  - 2026-12-07: open, The letta-ai/letta advisories page (opened) says there are no published security advisories; I did not re-open the langmem page.

### memory-2026-08-08
- Claim: Anthropic replaces the manual copy and paste memory export flow with a structured memory export, a downloadable file produced from settings or the account data export flow, documented in the Claude help centre.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-03)
- Source: https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude, Aug 2026
- Status: open
- Grades:
  - none yet
  - 2026-09-25: open, the Claude help centre export flow is unchanged: export still means asking Claude to write out memories verbatim and copying the text into a local file, and import is still described as experimental and in active development (source: https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude, Sep 2026)
  - 2026-10-02: open, the Claude help centre export flow is unchanged on 2026-10-02: ask Claude to write out memories verbatim and copy into a local file, no downloadable file or account data export path (source: https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude, Oct 2026)
  - 2026-12-07: open, The Claude help article (opened) still describes manual export, asking Claude to write out memories and copying them to a local file, with no downloadable file or data-export path. (source: https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude.md, Dec 2026)

### memory-2026-09-01
- Claim: Google announces availability of Private AI Compute server-side memory in a named Google consumer product (the Gemini app, a Pixel feature, or Android), stating that it is usable now or giving a dated rollout, on blog.google, deepmind.google, or a Google help page.
- Horizon: 0–12 months (logged 2026-09, resolve by 2027-06)
- Source: https://deepmind.google/blog/advancing-private-ai-compute-with-secure-server-side-memory/, Sep 2026
- Status: open
- Grades:
  - none yet
  - 2026-10-02: open, Google's 23 Sep 2026 DeepMind post says it "will bring" private server-side memory to Private AI Compute with no availability statement or dated rollout, and coverage (Help Net Security, TechRepublic) confirms no ship date or product named; no Google help page documents the feature (source: https://deepmind.google/blog/advancing-private-ai-compute-with-secure-server-side-memory/, Sep 2026)
  - 2026-12-07: open, Search found only Google's Nov 2025 Private AI Compute post (Pixel Magic Cue and Recorder) and no help page or blog stating that server-side memory is available or has a dated rollout.

### memory-2026-09-02
- Claim: Meta makes Muse Confidential VM (Muse data and conversations encrypted under a key only the user holds) available to Muse users on any plan, documented in Meta Newsroom or Muse help documentation. Tagged forward, pre-announced (CAL-009): announced 8 Sep 2026 for "later this year".
- Horizon: 0–12 months (logged 2026-09, resolve by 2027-03)
- Source: https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/, Sep 2026
- Status: open
- Grades:
  - none yet
  - 2026-10-02: open, Meta's 8 Sep 2026 newsroom post still says Muse Confidential VM arrives "later this year" and trade coverage describes it as not available at launch; no availability notice found by 2 Oct 2026, forward, pre-announced, resolve-by 2027-03 (source: https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/, Sep 2026)
  - 2026-12-07: open, Meta's help page could not be read (cookie wall) and coverage conflicts: one summary says the help page lists Confidential VM as an option, while a 20 Oct report says release date and breadth are unclear and access may be limited to Meta AI subscribers, so availability on any plan is unverified; forward, pre-announced.

### memory-2026-09-03
- Claim: Anthropic, OpenAI, or AWS ships and documents integrity protection for stored agent conversation history in Claude Code, Codex, or Kiro-CLI (signing or server-side verification of model messages) in release notes, a changelog, or a security advisory, or a CVE or GHSA is published for the conversation history poisoning technique Darktrace disclosed on 24 Sep 2026.
- Horizon: 0–12 months (logged 2026-09, resolve by 2027-03)
- Source: https://www.darktrace.com/blog/hijacking-agentic-harnesses-to-attack-an-organization, Sep 2026
- Status: open
- Grades:
  - none yet
  - 2026-10-02: open, Darktrace's post (24 Sep 2026, disclosure to the three vendors on 18 Aug 2026) documents no vendor response, fix or CVE; anthropics/claude-code advisories through 29 Sep 2026 and openai/codex advisories (last one Sep 2025) include nothing on conversation history integrity, and no Kiro-CLI advisory or signing announcement was found (Kiro advisory page not opened)
  - 2026-12-07: open, Darktrace's post and the Forkast coverage (opened) report no vendor response, fix or CVE, and I found no signing announcement.

### memory-2026-09-04
- Claim: The vzbv, or another EU member-state consumer organisation or BEUC, publicly announces a lawsuit, formal warning (Abmahnung), or complaint that specifically targets the persistent memory feature of ChatGPT, Claude, Gemini, Meta AI or Muse, or Microsoft Copilot.
- Horizon: 0–12 months (logged 2026-09, resolve by 2027-06)
- Source: https://www.ra-plutte.de/lg-koeln-sensible-daten-in-ki-chatbots/, Sep 2026
- Status: open
- Grades:
  - none yet
  - 2026-10-02: open, searches in English and German found no vzbv, Verbraucherzentrale or BEUC lawsuit, Abmahnung or complaint targeting a persistent memory feature; the Verbraucherzentrale NRW Abmahnung found concerns a medical practice chatbot's false titles (OLG Hamm), not memory (source: https://www.otto-schmidt.de/news/wirtschaftsrecht/zurechnung-von-falschangaben-eines-ki-chatbots-2026-05-13.html, May 2026)
  - 2026-12-07: open, German and English searches found Verbraucherzentrale actions against OpenAI and Anthropic over pricing, cancellation and imprint (beck-aktuell, 30 Nov 2026), none mentioning memory; the vzbv Snapchat My AI ruling concerns advertising data, not persistent memory.

### memory-2026-10-01
- Claim: Microsoft updates its Microsoft Learn page "Manage Copilot personalization and memory" (or a successor page) to state that Copilot memory actions (a memory being saved, updated or deleted) generate Purview audit log entries, by 2027-03. Actor chosen because Microsoft, not OpenAI or Anthropic, is the vendor moving first on enterprise memory compliance.
- Horizon: 0–12 months (logged 2026-10, resolve by 2027-03)
- Source: https://learn.microsoft.com/en-us/microsoft-365/copilot/copilot-personalization-memory, Sep 2026
- Status: open
- Grades:
  - none yet
 - 2026-12-07: open, The Microsoft Learn page 'Manage Copilot personalization and memory' (updated 3 Nov 2026) still says memory and personalization actions don't generate audit log entries in Purview.

### memory-2026-10-02
- Claim: Microsoft Learn documentation states that Purview retention policies or retention labels apply to Microsoft 365 Copilot memory (retention of inactive memory versions), by 2026-12.
- Horizon: 0–12 months (logged 2026-10, resolve by 2026-12)
- Source: https://mc.merill.net/message/MC1478965, Sep 2026
- Status: open
- Grades:
  - none yet
 - 2026-12-07: open, The Learn memory page (updated 3 Nov 2026) still says Purview retention doesn't apply to Copilot memory, and the retention page (updated June 2026) doesn't mention memory, although message center MC1478965 (24 Sep 2026) announces retention for Copilot memory with rollout finishing mid-October; resolve-by 2026-12 has not passed.

### memory-2026-12-01
- Claim: A member of the California Legislature introduces a 2027-28 session bill that requires consent or mandatory recording indicators for wearable recording devices (smart glasses or similar), successor to the vetoed SB 1130, shown on leginfo.legislature.ca.gov with an introduction date from 1 Dec 2026 to 28 Feb 2027.
- Horizon: 0–12 months (logged 2026-12, resolve by 2027-03)
- Source: https://fortune.com/2026/10/27/gavin-newsom-smart-glasses-privacy-bill-veto/, Oct 2026
- Origin: scenario output/2026-12-07-4/memory/scenario.md
- Baseline: as of 2026-12-07, SB 1130 (Wearable Device Privacy Protection Act, Sen. Reyes) was vetoed by Newsom in Sep 2026 as too broad. As of 27 Oct 2026 Reyes's office had not said whether she would reintroduce. No successor bill is known as of 7 Dec 2026.
- Status: open
- Grades:

### memory-2026-12-02
- Claim: Meta officially launches facial recognition (the reported 'Name Tag' feature) on its Ray-Ban or Oakley Meta smart glasses for users in at least one country, stated in a Meta newsroom post or reported by two major outlets as available, not testing or leaked, by 2027-06.
- Horizon: 0–12 months (logged 2026-12, resolve by 2027-06)
- Source: https://www.macrumors.com/2026/02/13/meta-facial-recognition-smart-glasses/, Feb 2026
- Origin: scenario output/2026-12-07-4/memory/scenario.md
- Baseline: as of 2026-12-07, Only reports exist. The NYT reported in Feb 2026 that Meta planned the feature, and June 2026 reports described code embedded in the Meta AI app. Meta has made no launch announcement, saying only that it is thinking through options.
- Status: open
- Grades:

### memory-2026-12-03
- Claim: Google (Google Photos) or Apple (Photos) announces a Memories or resurfacing control that lets users suppress content by emotional or event category (such as conflict, breakups or difficult periods) instead of only by person, pet, date or single item, in release notes, a help page or a newsroom post, by 2027-06. A failure to happen counts toward the scenario's default of engagement-tuned resurfacing.
- Horizon: 0–12 months (logged 2026-12, resolve by 2027-06)
- Source: https://support.google.com/photos/answer/9454489, Dec 2026
- Origin: scenario output/2026-12-07-4/memory/scenario.md
- Baseline: as of 2026-12-07, Google Photos lets users hide people, pets and dates, with 'Show less' and 'Blocked' levels. Apple Photos offers 'Feature Less' and 'Never Feature This Person'. No category-based controls were found in a Dec 2026 search, and neither vendor had announced a 2026 change.
- Status: open
- Grades:

## Resolved claims

### memory-2026-08-01
- Claim: A major agent or assistant platform (OpenAI, Anthropic, Microsoft, or OpenClaw) ships a user-visible memory-write provenance or confirmation control, documented in official product or developer documentation, showing the originating source of each persistent memory entry and/or requiring explicit confirmation before an agent writes to persistent memory.
- Horizon: 0–12 months (logged 2026-08, resolve by 2027-04)
- Source: https://thehackernews.com/2026/07/new-memghost-attack-plants-persistent.html, Jul 2026
- Status: confirmed
- Grades:
  - none yet
  - 2026-08-13: confirmed, Microsoft already ships an explicit confirmation control before persistent memory writes and documents it officially: the Visual Studio Copilot Memories post (15 Jan 2026) states that whenever Copilot is ready to save a new memory or update an existing one the user gets a confirmation nudge to review, accept or adjust before preferences are updated, and the Microsoft 365 Copilot memory support page states that Copilot asks the user whether to save information it judges worth remembering; the qualifying documentation predates the claim's own 2026-08 logging month by roughly seven months, so this confirmation measures retrieval coverage rather than foresight (CAL-004) (source: https://devblogs.microsoft.com/visualstudio/copilot-memories/, Jan 2026)

### memory-2026-07-02
- Claim: Memory portability becomes product: a major assistant vendor ships native memory export/import compatible with a competitor, or an open memory-exchange format gains two major implementations, by mid-2027.
- Horizon: 0–12 months (logged 2026-07, resolve by 2027-09)
- Source: https://plurality.network/blogs/best-universal-ai-memory-extensions-2026/, 2026
- Status: confirmed
- Grades:
 - none yet
 - 2026-08-04: confirmed, and confirmed by events that predate the claim being logged: Anthropic shipped native Claude memory import and export across providers (2 Mar 2026, documented in Claude's own help centre) and Google shipped Gemini Import Memory and Import Chat History from ChatGPT and Claude (26 Mar 2026), so two major assistant vendors already ship competitor-compatible memory portability (source: https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude, Aug 2026; https://9to5mac.com/2026/03/02/free-claude-users-can-now-use-memory-and-import-context-from-rivals/, Mar 2026)

### memory-2026-02-01
- Claim: Bounded AI-assisted workflows expand with stronger pre-deployment control checks in higher-impact contexts.
- Horizon: 0–12 months (logged 2026-02, resolve by 2027-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: confirmed
- Grades:
 - 2026-07: confirmed, 80.9% of technical teams past planning into agent testing/deployment with productized control patterns, though containment controls (37-40%) lag adoption; claim vague enough to be near-unfalsifiable (source: https://www.okta.com/newsroom/articles/ai-agents-at-work-2026-agentic-enterprise-security/, 2026)

### memory-2026-02-02
- Claim: Governance and legal teams gain earlier authority in implementation and procurement decisions.
- Horizon: 0–12 months (logged 2026-02, resolve by 2027-02)
- Source: none, seeded from pre-ledger 2026-02 run (method v1, ungrounded)
- Status: confirmed
- Grades:
 - 2026-07: confirmed, procurement routinely requires governance evidence and audit rights; 77% of orgs building formal AI governance programs; same vagueness caveat (source: https://prefactor.tech/learn/ai-governance-compliance-statistics, 2026)

### memory-2026-10-03
- Claim: GitHub announces that Copilot Memory is generally available (no longer public preview), in a github.blog changelog entry or the GitHub Docs Copilot Memory page, by 2027-03.
- Horizon: 0–12 months (logged 2026-10, resolve by 2027-03)
- Source: https://docs.github.com/en/copilot/concepts/agents/copilot-memory, Oct 2026
- Status: confirmed
- Grades:
  - none yet
 - 2026-12-07: confirmed, GitHub's changelog of 28 Oct 2026 states 'GitHub Copilot Memory is now generally available on paid Copilot plans'. (source: https://github.blog/changelog/2026-10-28-github-intelligence-puts-your-code-context-and-history-to-work, Oct 2026)
