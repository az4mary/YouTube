# Old Wiring Documentary — Decision Log

All dates are local project dates (America/Chicago). Every phase ends with an approval review. The assistant manages research and production. No later phase begins without the owner’s explicit approval.

## Phase 1 — Superseded editorial setup, 28 November 2026
- Visual style: cinematic historical documentary.
- Editorial approach: balanced, evidence-based and nonpartisan.
- Audience: broad English-speaking YouTube audience.
- The earlier fixed runtime and one-voice assumption are superseded by the owner’s later decisions in the Phase 3 review.
- Brand palette: Midnight `#10151E`, Slate `#263445`, Antique gold `#B99B67`, Ivory `#D7D2C7`, White `#FFFFFF`.

## Phase 2 — Approved, 28 November 2026
- Provisional working title: **Inside the Life and Career of Donald J. Trump**.
- The original documentary scope is a full-life chronological history, not a constitutional-power documentary. Constitutional and legal developments are strands within the chronology.
- Legal events must distinguish allegations, indictments, civil findings, criminal verdicts, judgments, sentences, dismissals, appeals and unresolved proceedings.
- Refresh moving developments at script lock and immediately before release.
- User authorized vidIQ generic research but not use of unrelated channel analytics.

## Phase 2.1 — Approved, 29 November 2026
- Documentary premise: chronological.
- Runtime: long-form; duration determined by the verified source material, complete narrative and pacing. No fixed numerical target or cap.
- Research: Perplexity Search + Context as primary research retrieval workflow.
- Production stack: vidIQ + Remotion + HyperFrames, assistant-led.
- Visual policy: authentic archival footage first, archival stills second, then actual source material (documents, transcripts, laws, data, maps and original audio). No AI historical reenactments.
- Viewer delivery: one continuous master preferred; modular internal segments are production units, not numbered viewer-facing episodes. Playlist parts are only a technical fallback and should not be represented as truly seamless if YouTube requires separate videos.
- Narration: multi-voice, scene-specific delivery. Voice identity, timbre, pacing, pronunciation, breath, pauses, emphasis and register are selected for function, not a single generic narrator.
- Legal proceedings are integrated chronologically.

## Phase 3 review — Revisions Required, 29 November 2026
- Owner approved the chronological story direction, source-driven duration, continuous master, archival/document/audio evidence hierarchy, multi-voice narration, integrated legal chronology and vidIQ/Remotion/HyperFrames stack.
- **Phase decision: REVISIONS REQUIRED. Phase 3 remains open.** Phase 4 script drafting is not authorized.
- New mandatory order of operations:
  1. Read the actual content of every single source registered for this project.
  2. Record what each source actually says, the claims/facts it supports, source type, relevant dates, caveats, duplicate status and exact scene(s) for which it may be used.
  3. Retrieve missing pages, primary documents and alternative accessible copies for blocked or invalid URLs; do not label a source read when only a search snippet/metadata was seen.
  4. Resolve key legal, historical and factual gaps; preserve conflicts and uncertain facts instead of smoothing them over.
  5. Develop and submit the complete chronological storyline and scene-beat architecture from the audited source base.
  6. Only after that storyline is approved may script drafting be proposed as the next phase.
- No script, narration generation, archival asset download, media generation, full assembly, rendering, livestream creation or publishing is authorized in Phase 3.
- Runtime must not be expressed as a numerical target or cap. The approved production goal is the complete history, bounded by verified material, narrative coherence and viewer comprehension.
- Narration must not rely on common generic/popular social-media or advertising voices. Plan for original custom-designed voices and multiple scene-specific voice treatments. Use an actual user-approved script excerpt as the audition text when voice design begins; do not invent a script just to generate voice samples.
- Owner authorized the assistant to use vidIQ credits for genuinely useful project tasks without repetitive per-call approval. Use only when a material benefit exists, preserve the current balance and log every paid call. This authorization does not extend to other paid providers or AI-generated historical imagery/reenactments.
- Current vidIQ balance audit (29 Nov 2026): 6,000 renewable credits, reset 29 Dec 2026; no add-on credits; 0 credits used during this audit. No paid asset was generated.
- Current vidIQ channel identity result labels the connected channel **Odd Wiring** / `@theoddwiring` (channel ID recorded only in the private tool audit). The approved public brand in this project is **Old Wiring**. Treat this mismatch as unresolved. Do not use channel-specific analytics, metadata writes, uploads, playlist changes or publishing until the owner confirms the exact intended YouTube channel and account. Generic vidIQ research remains usable.
- vidIQ has no exposed YouTube Live broadcast orchestration tool. The final-stage plan must include a cloud-hosted YouTube Live pipeline using YouTube Data API Live Streaming resources and a remote FFmpeg encoder; GitHub Actions for deployment/orchestration, not the sustained encoder; cloud VM/object storage/secret management; Colab only for testing. The code and infrastructure plan belong in the final-stage release package, not Phase 3 execution.
- Corrected source: previous S72 DVIDS URL pointed to an unrelated ski story. It is replaced by the correct CENTCOM release S81 and related video S82. Video S82 has not yet been visually inspected.
- Source audit matrix is `01_research/SOURCE_CONTENT_REVIEW.csv`; current 80-source register expanded to S93. `01_research/SOURCE_AUDIT_AND_STORYLINE.md` records evidence treatment, a provisional storyline and unresolved research requirements.

## Current status
- **Phase 3 — REVISIONS REQUIRED.**
- Next Phase 3 deliverable: completed source-content audit and source-derived storyline submitted for owner review.
- Do not begin Phase 4 or any later stage until explicit approval.

## Phase 3 revision update — source-content and release automation work, 29 November 2026
- Phase 3 remains **REVISIONS REQUIRED**. The owner’s eight decisions remain as logged above; the owner did not approve Phase 4.
- The source register and source-content review have been expanded from S01–S93 to S01–S95. S94 is the signed one-page Fulton County dismissal order (26 Nov 2025); S95 is the State’s nolle prosequi motion with Exhibit A (same date).
- S55 has been corrected to the actual 10 June 1975 Fair Housing consent order. It states the resolution was without admission and without merits adjudication; it contains separate provisions for dismissing pre-order personal-capacity claims and permanently enjoining Trump Management, Inc. The original 1973 complaint remains an outstanding source.
- S11 (House impeachment list) has been directly reviewed. S91 (GAO-22-105963) is now a retrieved 52-page primary report, with key findings, methods, selected appendices and important limits reviewed. S75 (Select Committee Final Report) has been obtained in GovInfo HTML and partially reviewed, but is not yet complete chapter-by-chapter.
- S85 (Nathan v Trump ECF 52) is now retrieved as a 67-page primary memorandum opinion; key sections of class certification, preliminary relief, injunction scope, bond and stay were reviewed. S84 (standalone ECF 51 injunction order) is still not directly captured; ECF 52 and the docket entry describe its effect. The injunction is preliminary and class-limited; do not describe it as a final merits judgment or universal invalidation of EO 14418.
- The Georgia case timeline now uses the actual prosecutor motion and judge’s signed order as primary records. The 23-page motion has only selected portions reviewed; remaining pages/footnotes and source exhibits still require reading.
- The source review matrix and audit report now distinguish direct primary records, selected excerpts, secondary reports, duplicates, blocked links and records still requiring review. A URL being present in the register is not evidence it has been read. Storyline lock remains blocked until the full source review queue has been completed and claim-to-scene mapping checked.
- The final-stage cloud YouTube Live code package has been added under `05_publish/code_templates/`, including OAuth callback, YouTube Live API resource creation/binding/transitions, an FFmpeg RTMPS encoder, systemd supervision, requirements and a GitHub validation workflow. These are unexecuted templates; no OAuth token, secret, VM, bucket, cloud billable resource, broadcast or channel write was created.
- Updated official YouTube Live API documentation is recorded in `REMOTE_LIVE_BROADCAST_ARCHITECTURE.md`. The API requires owner OAuth, a scheduled broadcast, a separate ingestion stream, binding, an active stream before testing/live transition, and explicit completion. GitHub Actions is finite orchestration; Compute Engine is the sustained encoder; Colab is not the production host.
- vidIQ owner-authorized discretionary credit use is in effect for materially useful tasks. Balance audit remains 6,000 renewable credits, 0 add-on, and 0 used during this revision. No paid generation or media asset creation occurred.
- The vidIQ-connected channel name still mismatches the approved Old Wiring public brand (“Odd Wiring” in the returned account record). Channel-specific analytics, metadata writes, uploads, playlist writes and publishing remain disabled until the owner resolves channel identity.
- Runtime wording remains source-driven with no numerical target or cap. The original chronological biography/history premise and archive-first/no-AI-history policy remain in force.
- No script, narration audition, archive acquisition, AI media, master assembly, render, livestream or publication has begun.


## Phase 3 revision update — source audit increment, 29 November 2026
- Source register and review matrix now extend through **S96**. A new primary source S96 records the 23 Nov 2026 Second Circuit order in the New York criminal case.
- Newly read: S06 campaign press release complete text via Presidency Project search index; S07 full Presidency Project event timeline; S28 direct Reuters report; S31 AP’s own decision-desk call chronology; S61 full AP report on 5 Nov state oral argument; S62 full AP report on the 23 Nov federal removal order; S66 full AP report on 29 Jan 2025 co-defendant dismissal; S96 primary two-page Second Circuit order.
- The audit has found a major S07 error: the source says Trump had 213 electoral votes in 2020; NARA records 232. S07 is navigation/checklist only and no claims should be taken from it without linked primary verification.
- S46/S76, S73 and S80 are now marked as duplicates/derivative sources and must not be counted as independent corroboration. S68 is an unreviewed rolling feed; S31 is AP’s call chronology and is not a certification record.
- Full report review remains incomplete for S75 (Select Committee final report), S91 (GAO report), S95 (Georgia prosecutor’s motion), S85/ECF 51 exact operative order and the current appellate docket. S82 DVIDS video has not been visually inspected; S96 reasoned opinion is still outstanding. The source-audit file details the full open queue.
- **Phase 3 remains REVISIONS REQUIRED.** The complete non-duplicate source set must be read or explicitly excluded, claim-to-source and source-to-scene mapping validated, then the chronological storyline submitted for review. No script drafting or later production is authorized.


## Phase 3 source-audit update — original Fair Housing complaint retrieved, 29 November 2026
- Source register and review matrix now extend through **S97**. New S97 is the original 15 Oct 1973 Fair Housing Act complaint in *United States v. Fred C. Trump et al.*, case 73 C 1529. The complete four-page text was retrieved; the first three pages were visually checked, while the signature-page screenshot failed.
- S97 records the government’s allegations and requested injunction only. It is not a judgment. It must be paired with S55, the 1975 consent order, which documents defendants’ vigorous denial and settlement without merits adjudication or admission of liability.
- The source audit remains open, and Phase 3 remains REVISIONS REQUIRED. No Phase 4 script work is authorized.


## Phase 3 revision update — corporate chronology source read, 29 November 2026
- **Phase 3 remains REVISIONS REQUIRED.** No scriptwriting or later production stage has begun.
- S05, The Trump Organization’s official corporate timeline, has now been read as a complete page and its source-content review updated. The source reports selected corporate milestones from the Commodore/Grand Hyatt project through Trump’s branded properties, casinos, hotels, golf properties, *The Apprentice*, overseas acquisitions and the Washington Old Post Office project.
- S05 is explicitly classified as first-party promotional material. It is suitable to show how the company represented its projects and to identify research/archive targets, not as independent proof of business success, project economics, financial performance, ownership or legal outcomes. Milestones must be independently checked against primary property, permit, bankruptcy, securities, financial and contemporaneous records. Its positive language about casino success must be compared with the Chapter 11 record and independent reporting.
- The current register and review matrix contain 97 IDs (S01–S97), but that is the **registered source count, not the read/verified count**. Some entries remain partial, blocked, duplicate, unsuitable, or awaiting full-content/rights review. The source-to-scene map and storyline remain provisional until each non-duplicate source is reviewed or expressly excluded with a documented replacement and reason.


## Phase 3 source audit correction — 29 November 2026
- The older entries above that state the source register as S01–S93, S01–S95 or S01–S96 are historical progress snapshots. The current register and content-review matrix both contain **97 IDs, S01–S97**. This is the number of registered source entries, not the number of sources fully read.
- S05 (The Trump Organization’s corporate timeline) is now a full-page read. It is first-party promotional self-presentation and may be used only to report the company’s own representation or to identify milestone leads; each fact and any positive performance claim requires independent verification.
- The 15 October 1973 Fair Housing complaint is now S97, read as a primary pleading. It records allegations made by the United States, not adjudicated facts. Pair it with S55 (the 10 June 1975 consent order), which records the defendants’ denials and a resolution without admission or merits adjudication. The remaining Fair Housing docket is still open if deeper litigation history is material.
- The source audit is not complete. No storyline lock and no Phase 4 script drafting is authorized.
