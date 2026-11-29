# Old Wiring — Tool Integration Audit

**Audit date:** 29 November 2026  
**Current project phase:** Phase 3 — Revisions Required.  
**Scope:** verified tool access and capabilities, not a promise that all assets have been generated or that a cloud workflow has been deployed.

## Brand and connected YouTube identity

- Approved public brand: **Old Wiring**.
- The currently exposed vidIQ user-channel lookup returns a channel label **Odd Wiring**, handle `@theoddwiring`, and one channel ID. This does not match the owner-approved Old Wiring brand spelling. Treat identity as unresolved until the owner confirms the correct channel/account.
- No channel-specific analytics, account writes, video uploads, metadata changes, playlist changes or publishing are permitted to this channel until identity is resolved. Generic public research tools remain usable.
- No credentials, OAuth tokens, refresh tokens or stream keys are written in this project.

## vidIQ recheck — verified 29 November 2026

- Current balance: 6,000 renewable credits, no add-on credits; 0 credits used in this audit. Renewable balance resets 29 December 2026.
- Available feature families in the connected tool surface: public idea/outlier discovery; keyword research; title generation/scoring; thumbnail generation/scoring/refinement; B-roll search; voiceover generation; voice clone workflow; music; motion graphics; video generation; multi-scene video studio; composition; media import; video clipping; trimming; audio extraction; thumbnail frame extraction; transcription; loudness normalization; channel/video analytics; audience insights; metadata and YouTube publishing tools.
- These functions do not imply unrestricted rights. `find_broll` returns stock clips with attribution requirements. Generative image/video features are not approved for historical evidence. Media import is not the same as YouTube upload. Composition is not a livestream publisher.
- `vidiq_compose` has a maximum output length of 240 seconds, 50 scenes and 50 overlays. It is suitable for short evidence modules, not the whole documentary. Remotion remains the continuous-master assembly engine.
- The current model catalogue includes MiniMax H3, Wan 3, Gemini Omni Flash, Seedance 2/2 Fast/2.5 and Veo 3.1 variants; image catalogue includes Nano Banana Pro/2.1, GPT Image and Ideogram. No AI video/image model will be used for historical reenactment or fabricated evidence.
- No active vidIQ jobs were found. No paid job/asset was started in the audit.
- The owner has authorized meaningful vidIQ credit use without a repetitive approval turn. Every paid call will be logged in `00_project_admin/VIDIQ_SPEND_LOG.csv` using returned `_credits.used` and verified balance. Never retry a paid generation without checking job status first.

## Narration tools

- vidIQ offers a voice library and scene-line voiceover support, but its standard voices are not the intended default because the owner wants to avoid familiar mass-used YouTube/advertising voices.
- ElevenLabs exposes `creative_design_voice`: it can create three new voice previews, but requires a user-provided 100–1,000 character audition text and language. Use a user-approved excerpt of the actual script only after the script phase; do not invent filler text. The owner then chooses one preview to save.
- HeyGen exposes custom `design_voice`; it is an alternative custom-voice provider. ElevenLabs’ three-preview/select/save workflow is the preferred route for auditioning a distinctive voice identity.
- Runway workspace is authenticated but Free with 0 credits and no available video or speech models; image generation exists but is not approved for historic images.
- No custom voice has yet been designed, saved or generated.

## Production stack

| Tool | Verified state | Project function |
|---|---|---|
| Perplexity Search + Context API | Search/context tools available; used in current source review | Primary URL discovery and page retrieval. Search snippet is not counted as full source reading. |
| Boords | In prior test, project list and test script creation succeeded; test script is not documentary content | Collaborative script/storyboard after source-storyline sign-off. |
| Remotion | Skill documentation available; no local build/render test made in this audit | Continuous long-form master assembly, audio timing, sequence stitching and export. |
| HyperFrames | Skill and CLI documentation available; no build/render test made in this audit | Programmatic documents, charts, maps, titles, captions and motion graphics. |
| Canva | Owner reports it is running; earlier connector link issue superseded by owner statement | Wordmark, channel design and thumbnail layout when requested. |
| MotionVid | Read-only catalogues previously accessible; generation requires owner approval | Not used for historical reenactment; no generation in current phase. |
| vidIQ | Verified balance/model/voice/account/job checks this turn | Generic research/packaging and approved creation/assembly subcomponents. |
| ElevenLabs | Voice design/read/search tools exposed | Preferred custom voice audition after script approval. |
| HeyGen | Connected, custom voice design tool exposed | Alternative custom voice design and future production options. |
| Runway | Authenticated free workspace; image models only, 0 credits; no video/speech model available | Not a current core video/speech engine. |

## Live broadcast tools — no native vidIQ live control

No exposed vidIQ tool creates a YouTube Live broadcast or provides a persistent cloud encoder. The final stage therefore uses the YouTube Live Streaming API plus an independent cloud compute process. The design is captured in `05_publish/REMOTE_LIVE_BROADCAST_ARCHITECTURE.md`. GitHub Actions orchestrates deployment; a GCE/EC2 worker runs FFmpeg; Colab is for prototype testing only. No cloud resource, API credential or live broadcast has been created.

## Restrictions and next verified tests

- Do not use `Odd Wiring` account’s private analytics until the owner confirms whether it is the intended channel.
- No Phase 4 script, voice generation, archive acquisition, rights transfer, edit, render, YouTube write, public upload or live broadcast in Phase 3.
- Before production use, test Remotion/HyperFrames project build and rendering in the intended environment, and confirm the Boords target project/workspace.
- For each archive asset, verify source, file, exact scene/date, license/right-to-use and required credit. Publicly viewable is not equivalent to licensed.

## Phase 3 source and cloud code update — 29 November 2026

- Source register now runs S01–S97. See `01_research/SOURCE_CONTENT_REVIEW.csv` for exact per-source read status and next action.
- Newly verified primary material: original 1975 Fair Housing consent order (S55), official House impeachment list (S11), GAO-22-105963 52-page report (S91), Fulton County dismissal order and nolle prosequi motion (S94–S95), and D.D.C. *Nathan v. Trump* ECF 52 (S85). Select Committee Final Report (S75) is directly retrieved but remains partially read, not fully audited.
- The old DVIDS URL S72 was an incorrect unrelated ski-story destination; use the corrected CENTCOM/DVIDS entries only after visual verification of S82.
- YouTube Live API templates now exist under `05_publish/code_templates/`. Python compile and Bash syntax checks passed. No API requests, OAuth consent, secret creation, VM deployment, broadcast insert, binding, testing or going-live calls were made.
- The cloud design uses GitHub Actions for finite code validation/deployment, GCP Secret Manager for OAuth/stream credentials, GCS for the approved master, and a Google Compute Engine VM running FFmpeg over RTMPS. Colab remains prototype-only.
- The OAuth/web callback and API control scripts are skeleton templates that require final-stage security review and configuration. The current Old Wiring/“Odd Wiring” channel mismatch remains a hard stop for writes.
- vidIQ 6,000 renewable credits at the time of audit, 0 add-on, 0 used in this work. No paid credits have been consumed.


## Source audit and workflow update — 29 November 2026

- Source register and content-review matrix now run S01–S97. The original 15 Oct 1973 Fair Housing complaint has been retrieved as S97 and paired with S55, the 1975 consent order. The complaint is an allegation record, not a finding.
- S07, the Presidency Project event timeline, has now been read in full as a secondary link index. It contains a material 2020 Electoral College numerical error (213 rather than NARA’s 232) and over-compressed legal descriptions; it must not be used as the authority for claims.
- S96 is the two-page Second Circuit order of 23 Nov 2026 in the New York criminal case. It is a procedural remand for a second removal attempt, not a conviction reversal or immunity ruling.
- Latest matrix includes actual content, intended use, limitations and duplicate/replacement relationship per source. It still contains partial readings and unresolved pages: S75, S91, S95, S84 and S85, as well as the still-unwatched S82 video and pending S96 reasoned opinion.
- Phase 3 remains open; no script, paid media generation, archive acquisition, assembly, rendering or publishing has started.


## Source workflow update — 29 November 2026

- S05 (The Trump Organization’s official corporate timeline) has now been read as a complete page. It is classified as self-presentation and research lead only, not independent validation of company success or financial outcomes. The source-content matrix records its selective milestones and promotional framing.
- The full source-content audit remains open. There are 97 registered source IDs but a material subset remains partial, duplicate, blocked, metadata-only, or pending visual/right-clearance review. Do not describe the register count as the number of fully read sources.
- The 1973 Fair Housing complaint is now S97 and has been retrieved; its allegations must be paired with the 1975 consent order S55, which records vigorous denials and resolution without a merits adjudication or admission.
