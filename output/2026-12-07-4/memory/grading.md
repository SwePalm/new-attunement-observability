# Grading: memory, 2026-12-07

Scorecard: open 15, confirmed 1, decayed 0, falsified 0, expired 0

## Resolved this run

- **memory-2026-10-03**: confirmed, forward. GitHub's changelog of 28 Oct 2026 states 'GitHub Copilot Memory is now generally available on paid Copilot plans'. (source: https://github.blog/changelog/2026-10-28-github-intelligence-puts-your-code-context-and-history-to-work, Oct 2026)

## One event, several claims

- GitHub changelog 28 Oct 2026 announces Copilot Memory generally available on paid plans: memory-2026-10-03

## Surprises

- memory-2026-10-02 looked likely to be confirmed because Microsoft announced Purview retention for Copilot memory (MC1478965, rollout by mid-October), but the Learn memory page updated 3 Nov 2026 still says retention does not apply.
- memory-2026-09-04 stayed open even though consumer groups (Brandenburg, Niedersachsen) sued or warned OpenAI and Anthropic in Nov 2026, because those actions concern pricing and cancellation, not memory.
- memory-2026-08-06 stayed open although Strands published another advisory on 30 Nov 2026; it concerns the http_request tool, not a memory tool.

## Still open

- memory-2026-07-01: Standard searches for DPA/EDPB/AG guidance found only general chatbot guidance (Liechtenstein, AEPD, EDPS, Dutch AP) and nothing specific to persistent assistant memory; resolve-by 2027-09 not passed.
- memory-2026-07-03: The Mem0 and Strands searches I ran surfaced only vulnerability disclosures, with no documented leak or subpoena of assistant memory harming a named person; no qualifying source.
- memory-2026-08-02: OpenAI help-center search results still say deleting a chat does not delete a saved memory made from it (search results only; page not opened), and Claude's help text was last seen saying the same; no guarantee documented.
- memory-2026-08-03: The MCP GitHub releases page (opened) still lists 2026-07-28 as the latest stable release with nothing newer, and no memory extension appeared in searches.
- memory-2026-08-04: Search found only Mem0 open-source CVEs (e.g. CVE-2026-31240 to 31245, CVE-2026-59705, unauthenticated API access) and no vendor-disclosed hosted incident or KEV addition for a memory-layer component.
- memory-2026-08-05: Search of Compliance API docs and release notes shows sessions GA (26 Aug 2026) and 100 integrations (29 Sep 2026) but no memory-store endpoint.
- memory-2026-08-06: The strands-agents/tools advisories page (opened) shows two later advisories (GHSA-qjx4-hg6g-2f34, environment tool, 28 Oct; GHSA-7856-jqx5-q7fv, http_request, 30 Nov), neither affecting a memory tool, so no new memory advisory yet; resolve-by 2026-12 has not passed.
- memory-2026-08-07: The letta-ai/letta advisories page (opened) says there are no published security advisories; I did not re-open the langmem page.
- memory-2026-08-08: The Claude help article (opened) still describes manual export, asking Claude to write out memories and copying them to a local file, with no downloadable file or data-export path.
- memory-2026-09-01: Search found only Google's Nov 2025 Private AI Compute post (Pixel Magic Cue and Recorder) and no help page or blog stating that server-side memory is available or has a dated rollout.
- memory-2026-09-02: Meta's help page could not be read (cookie wall) and coverage conflicts: one summary says the help page lists Confidential VM as an option, while a 20 Oct report says release date and breadth are unclear and access may be limited to Meta AI subscribers, so availability on any plan is unverified; forward, pre-announced.
- memory-2026-09-03: Darktrace's post and the Forkast coverage (opened) report no vendor response, fix or CVE, and I found no signing announcement.
- memory-2026-09-04: German and English searches found Verbraucherzentrale actions against OpenAI and Anthropic over pricing, cancellation and imprint (beck-aktuell, 30 Nov 2026), none mentioning memory; the vzbv Snapchat My AI ruling concerns advertising data, not persistent memory.
- memory-2026-10-01: The Microsoft Learn page 'Manage Copilot personalization and memory' (updated 3 Nov 2026) still says memory and personalization actions don't generate audit log entries in Purview.
- memory-2026-10-02: The Learn memory page (updated 3 Nov 2026) still says Purview retention doesn't apply to Copilot memory, and the retention page (updated June 2026) doesn't mention memory, although message center MC1478965 (24 Sep 2026) announces retention for Copilot memory with rollout finishing mid-October; resolve-by 2026-12 has not passed.
