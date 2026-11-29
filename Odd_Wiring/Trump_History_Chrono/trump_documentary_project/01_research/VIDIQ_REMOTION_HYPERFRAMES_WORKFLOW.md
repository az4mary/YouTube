# OLD WIRING — vidIQ / REMOTION / HYPERFRAMES WORKFLOW

## Current production rule

Phase 3 is still open. The present task is source-by-source reading and storyline development, not script, voice, media generation, assembly or publishing. The owner authorizes meaningful vidIQ credit use without repetitive approval gates; every paid vidIQ call must be logged with task, price/credits used and remaining balance. Do not spend credits simply to demonstrate a function. This credit authorization does not cover paid non-vidIQ services or historical AI reenactments.

## vidIQ capability recheck — 29 November 2026

Read-only account results:
- Balance: 6,000 renewable credits, zero add-on credits, next renewal 29 December 2026; zero credits were used during this audit.
- Account identity label: **Odd Wiring** / `@theoddwiring`; this differs from the approved public brand **Old Wiring**. No channel-specific analytics, metadata updates, uploads, playlist writes or publishing until the owner confirms the exact connected channel.
- Current available tools include source-independent idea/outlier and keyword research; title generation/scoring; thumbnail creation/scoring/refinement; B-roll search; voiceover; voice cloning workflows; original music; motion graphics; video generation; video studio; compose; media import; clipping; trimming; frame/audio extraction; transcription; loudness normalization; video analytics and publishing/metadata tools. These tools are not interchangeable: e.g., importing a video into the vidIQ library is not the same as uploading it to YouTube.
- Current model list includes MiniMax H3, Wan 3, Gemini Omni Flash, Seedance 2/2 Fast/2.5 and Veo 3.1 variants for synthetic video, and Nano Banana / GPT Image / Ideogram models for image generation. These generative visual functions are prohibited for historical reenactment/evidence under the project’s visual policy.
- `vidiq_find_broll` can retrieve licensed stock clips but requires photographer attribution and a link to the source page. It may support non-historical present-day context only, where the source and license are suitable.
- `vidiq_compose` assembles scenes, images, audio, overlays and captions, but has a maximum composition length of 240 seconds, 50 scenes and 50 overlays. It is not the long master editor.
- vidIQ does not expose a YouTube Live Streaming API control or an off-PC persistent encoder. Use YouTube’s Live Streaming API and an external cloud host at the final publishing stage.

## Tool allocation

| Work | Primary tool | Actual use and limit |
|---|---|---|
| Source discovery and retrieval | Perplexity Search + Context | Search finds URLs/snippets; Context retrieves known pages. Keep exact URL, retrieval date and actual pages read. Search snippets alone do not count as read. |
| Secondary discovery | Exa/Tavily selectively | Use only when alternate retrieval or independent discovery adds a material benefit. Do not run multiple search engines by default. |
| Channel-independent packaging research | vidIQ | Titles, keyword demand, competitor discovery and generic packaging; channel-specific tools only after channel identity is reconciled. |
| Archival supporting clips | Official archives first; vidIQ B-roll only for non-historical contextual imagery | Attribution is required for vidIQ stock B-roll. Never present stock or AI-created footage as original archival evidence. |
| Original document/data motion | HyperFrames | Animate real documents, maps, data, dates and records with source labels and exact values. |
| Long-form assembly | Remotion | Continuous audio/video sequencing, exact line placement, pauses, custom voices, captions, transitions, modular stitching and master export. |
| Short internal component renders | vidIQ compose | Only appropriate for short component sequences; subject to 240-second composition limit. |
| Live broadcast/publishing | YouTube Live Streaming API + cloud VM | Programmatic broadcast creation, RTMPS ingest, health monitoring and completion; detailed in `05_publish/REMOTE_LIVE_BROADCAST_ARCHITECTURE.md`. |

## Narration: custom, distinctive, scene-led

Do not select a common stock voice merely because its description says “professional narrator.” The owner specifically wants to avoid widely repeated YouTube/advertising voices. Use an intentional multi-voice plan, with a connective lead and selected alternate voices for distinct narrative functions; let actual archival voices speak where original audio is evidence.

A design tool is available through ElevenLabs: `creative_design_voice` generates three new voice previews but requires user-provided sample text (100–1,000 characters) and language. The actual approved script excerpt must be used for auditions; no placeholder script should be invented just to spend credits. The selected custom voice can then be saved to the workspace. HeyGen also exposes voice design, but ElevenLabs provides a preview/choice/save workflow. Runway voice generation is unavailable in its currently connected free workspace. vidIQ stock voice profiles are available but are not the default plan.

Every spoken line will have a scene voice, pronunciation key, performance register, pacing, breath, silence, pauses, emphasis, audio source and mix notes. Do not synthetically imitate real public figures or journalists.

## Archive-first visual rule

Actual archival footage → actual archival photograph → the original document/data/map/transcript/audio. No AI-created historical reenactments. If the historical evidence is an original speech or recording, use the actual recording, source card and transcript. If only a written record exists, show/animate the actual record, not a fabricated reenactment.

## Continuous master

Build internal sequences with stable IDs, source manifests, voice assignments, exact timecodes, graphics and continuity metadata. Remotion joins them into one uninterrupted master. Playlist parts are a technical fallback; separate YouTube videos cannot be guaranteed to play without buffering or a visible inter-video transition.

## Paid generation and audit trail

The owner has authorized use of vidIQ credits when materially useful, without a separate approval turn for every vidIQ call. Keep the following ledger in `00_project_admin/VIDIQ_SPEND_LOG.csv`: UTC date/time, operation, project purpose, tool/job ID, credits used from returned `_credits.used`, balance before/after and output URL. Do not infer charges if the tool did not return them. Never silently retry a paid job; check the job list/status first.

## Phase gates

- Phase 3: source reading, verification, storyline — no script or media generation.
- Phase 4 after explicit approval: full script grounded in the approved source/storyline map.
- Subsequent approved phases: custom voice auditions, archival asset acquisition/rights, storyboard, assembly, quality review, master render and publishing.
