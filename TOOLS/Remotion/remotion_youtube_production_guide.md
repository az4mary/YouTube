# Remotion Master Reference Guide — Advanced Expert Edition for YouTube & Multi-Format Production

*Authored & maintained by **Marcus Vance — Advanced Remotion Expert**.*
*Compiled from a full-sitemap audit of [`https://www.remotion.dev/`](https://www.remotion.dev/) (1,618 indexed URLs; ~190+ official pages read across homepage, API reference, docs, elements, effects, LUTs, SFX, Recorder, templates, troubleshooting, and v5.0 migration notes as of December 2026 / Remotion v4.0.550+).*

> **Team Context & Licensing Status:** For a **2-person team**, Remotion is **100% Free** under the Free License (individuals and organizations/teams up to **3 total headcount**, including founders and contractors, even if incorporated). This includes **all framework features, unlimited commercial use, and unlimited local or cloud/automated renders** with no license fee or account required. *(Note: Paid Remotion Store add-ons—Editor Starter, `<Timeline />`, Watercolor Map—remain optional one-time purchases. Starting in Remotion 5.0, pass `"free-license"` as the license key when required.)*

---

## Table of Contents

1. [Executive Summary & Consultation Index for AI Agents](#1-executive-summary--consultation-index-for-ai-agents)
2. [Every Output Format Remotion Can Render (Beyond Video!)](#2-every-output-format-remotion-can-render-beyond-video)
3. [Three Creation Modes: Agentic, Interactive Studio & Programmatic](#3-three-creation-modes-agentic-interactive-studio--programmatic)
4. [Core Engine Architecture, Timing, Math & Animation Primitives](#4-core-engine-architecture-timing-math--animation-primitives)
5. [Media Engineering: Video, Audio, Mediabunny, Speed, Pitch & SFX](#5-media-engineering-video-audio-mediabunny-speed-pitch--sfx)
6. [Visual Effects (92 Presets), Shaders, `<HtmlInCanvas>`, LUTs & Video Matting](#6-visual-effects-92-presets-shaders-htmlincanvas-luts--video-matting)
7. [Transitions, Motion Blur, Vector/SVG, Hand-Drawn, 3D, Maps & External Tools](#7-transitions-motion-blur-vectorsvg-hand-drawn-3d-maps--external-tools)
8. [Captions, Transcription (4 Engines) & Localization Pipelines](#8-captions-transcription-4-engines--localization-pipelines)
9. [Official Built-in Elements Catalog (58 Elements) & Element Libraries](#9-official-built-in-elements-catalog-58-elements--element-libraries)
10. [Remotion Recorder, Canvas Capture & Screen/Tutorial Production](#10-remotion-recorder-canvas-capture--screentutorial-production)
11. [NLE Interoperability (DaVinci Resolve, Premiere Pro, After Effects, OBS)](#11-nle-interoperability-davinci-resolve-premiere-pro-after-effects-obs)
12. [Rendering, Codecs, Quality, Scaling, GPU & Cloud Infrastructure](#12-rendering-codecs-quality-scaling-gpu--cloud-infrastructure)
13. [Embedding, Multi-Framework Apps, Testing & AI SaaS Compilation](#13-embedding-multi-framework-apps-testing--ai-saas-compilation)
14. [Complete Official Packages & Templates Inventory](#14-complete-official-packages--templates-inventory)
15. [YouTube Channel Architecture Playbooks (By Channel Type)](#15-youtube-channel-architecture-playbooks-by-channel-type)
16. [Advanced Troubleshooting, Platform Gotchas & Remotion 5.0 Roadmap](#16-advanced-troubleshooting-platform-gotchas--remotion-50-roadmap)

---

## 1. Executive Summary & Consultation Index for AI Agents

Use this table when another AI agent consults on a specific YouTube or content-production task:

| Agent / Project Goal | Recommended Remotion Capabilities | Jump To |
| :--- | :--- | :--- |
| **Non-video outputs** (thumbnails, PDFs, GIFs, audio stems, SRT, chapters, VFX frame sequences) | `<Still>` (`png`/`jpeg`/`webp`/`pdf`), `--codec=gif`, `--sequence`, `--separate-audio-to`, audio-only codecs, `<Artifact>` + `Artifact.Thumbnail`, `.otio` | [Section 2](#2-every-output-format-remotion-can-render-beyond-video) |
| **AI-driven / prompt-to-video creation** | 14 Agent Skills (`npx remotion skills add`), 6 IDE plugins, WebMCP Studio control, JIT browser compilation | [Section 3.1](#31-agentic-video-creation-skills-plugins-webmcp--mcp) |
| **Visual editing by a human/editor** | Two-way Remotion Studio (drag/scale/rotate/crop/keyframes saved back to code), `Interactive.create()`, Zod defaultProps forms, `remotion.new`, VPS Studio | [Section 3.2](#32-interactive-visual-editing-remotion-studio--remotionnew) |
| **Hybrid editing with DaVinci Resolve / Premiere / AE** | OpenTimelineIO (`.otio`) import & export, ProRes 4444 alpha overlays, Bodymovin/Lottie import, Motion Design Systems | [Section 11](#11-nle-interoperability-davinci-resolve-premiere-pro-after-effects-obs) |
| **Talking-head / facecam + screen tutorials** | Remotion Recorder (4 synced streams, Whisper silence removal, B-roll, chapters, `loudnorm`), Canvas Capture, Code Hike, `@remotion/mac-cursors` | [Section 10](#10-remotion-recorder-canvas-capture--screentutorial-production) |
| **Video essays, documentaries, explainers** | MapLibre/Mapbox/CesiumJS maps, `@remotion/rough-notation`, WebGPU video matting (text behind subject), 92 effects, 12 LUTs | [Section 6](#6-visual-effects-92-presets-shaders-htmlincanvas-luts--video-matting), [Section 7](#7-transitions-motion-blur-vectorsvg-hand-drawn-3d-maps--external-tools) |
| **YouTube Shorts / Reels / TikTok factory** | `@remotion/whisper-webgpu` / `whisper.cpp` / ElevenLabs captions, `createTikTokStyleCaptions()`, `@remotion/rounded-text-box`, `@remotion/sfx`, `remotion-qa` | [Section 8](#8-captions-transcription-4-engines--localization-pipelines), [Section 15](#15-youtube-channel-architecture-playbooks-by-channel-type) |
| **High-volume batch / cloud / 4K rendering** | `--scale=2`, Windows NVENC hardware encoding, parallel encoding, dataset render loops, AWS Lambda (200× concurrency), Vercel Sandbox | [Section 12](#12-rendering-codecs-quality-scaling-gpu--cloud-infrastructure) |
| **Debugging render crashes, flicker, timeouts, OOM** | Troubleshooting matrix (`--gl`, `--crf` vs NVENC, Windows `--props`, `delayRender`, `SIGKILL`, CSS animation trap) | [Section 16](#16-advanced-troubleshooting-platform-gotchas--remotion-50-roadmap) |

---

## 2. Every Output Format Remotion Can Render (Beyond Video!)

Remotion is a **general-purpose deterministic React rendering engine**, not just an MP4 exporter. From a single codebase, you can render **10 distinct categories of files and outputs**:

| Output Category | File Formats / Extensions | Primary APIs & CLI Commands | Key Use Cases for YouTube Channels |
| :--- | :--- | :--- | :--- |
| **1. Standard & Master Videos** | `.mp4`, `.mov`, `.mkv`, `.webm`, `.hevc`, `.ts`, `.mxf` (`h264`, `h265`, `vp8`, `vp9`, `av1`, `prores`, `h264-mkv`, `h264-ts`) | `npx remotion render`, `renderMedia()`, `renderMediaOnLambda()`, `renderMediaOnVercel()`, `renderMediaOnWeb()` | 16:9 YouTube uploads, 9:16 Shorts, 4K upscaled masters, broadcast/NLE intermediates |
| **2. Still Images (Thumbnails & Graphics)** | **`PNG`**, **`JPEG`**, **`WebP`** | `<Still>`, `npx remotion still --image-format=png\|jpeg\|webp`, `renderStill()`, `renderStillOnWeb()`, `renderStillOnLambda()`, `renderStillOnVercel()` | Programmatic YouTube thumbnails, A/B test thumbnail batches, Community post graphics, social cards, OG images, channel banners |
| **3. Printable / Vector PDF Documents** | **`PDF`** | `<Still>`, `npx remotion still MyDoc out.pdf --image-format=pdf`, `renderStill({ imageFormat: 'pdf' })` | Sponsor media kits, downloadable episode cheat sheets / lead magnets, slide decks, show notes, printable infographics |
| **4. Animated GIFs (Opaque & Transparent)** | **`.gif`** | `npx remotion render --codec=gif` (`--every-nth-frame=2`, `--number-of-gif-loops=0\|N\|null`, `--image-format=png` for transparent GIFs) | YouTube Community posts, X/Twitter/Discord teasers, newsletter embeds, UI micro-demo loops |
| **5. Frame-by-Frame Image Sequences** | Folder of **`JPEG`** or **`PNG`** (with alpha) frames | `npx remotion render --sequence` (`--image-format=png` for alpha), `renderFrames()`, `renderFramesOnWeb()`, `renderFramesOnLambda()` | VFX compositing pipelines in Blender, After Effects, Nuke, or DaVinci Fusion; sprite sheets; custom FFmpeg/color pipelines |
| **6. Audio-Only Masters** | Server/CLI: **`MP3`**, **`AAC`**, **`WAV`**<br>Client-side (`renderMediaOnWeb`): **`WAV`**, **`MP3`**, **`AAC`**, **`OGG`**, **`FLAC`** | `npx remotion render MyComp out.mp3` (or `--codec=mp3\|aac\|wav`), `renderMedia({ codec: 'wav' })`, Lambda/Vercel (`imageFormat: 'none'`) | Podcast audio feeds, standalone voiceover/music mixes, SFX stems, audio previews |
| **7. Simultaneous Separate Audio Stem + Video-Only** | Video file + separate audio file (or muted video) | `--separate-audio-to=/abs/path/audio.aac` (CLI, `renderMedia`, Lambda, Vercel); `--muted` (omit audio); `--enforce-audio-track` (silent track for chunk stitching) | Delivering clean split video + audio stems to editors/mixers or automated dubbing workflows in a single render pass |
| **8. Transparent Alpha Overlays** | **ProRes 4444 / 4444-XQ `.mov`** (`yuva444p10le`), **WebM VP8/VP9 `.webm`** (`yuva420p`) | `--image-format=png --pixel-format=yuva444p10le --codec=prores --prores-profile=4444` (NLE) or `--pixel-format=yuva420p --codec=vp8\|vp9` (OBS/web) | Lower thirds, subscribe nudges, OBS livestream stingers, callouts, animated logos dropped over footage in DaVinci/Premiere/FCP |
| **9. Arbitrary Sidecar Files & Inline Frame Thumbnails** | **`.srt`**, **`.vtt`**, **`.txt`**, **`.json`**, **`.csv`**, any text `string` or binary `Uint8Array`, plus **`Artifact.Thumbnail`** | `<Artifact filename="..." content={...} />` & `<Artifact content={Artifact.Thumbnail} filename="thumb.jpeg" />` (render on 1 frame only!) | Auto-emit YouTube `.srt` subtitles, `chapters.txt` (`00:00 Intro`), `CREDITS.txt`, render telemetry JSON, and frame thumbnails alongside the video in one render! *(Not supported on `@remotion/cloudrun`; browser Studio packages video + artifacts in a single ZIP)* |
| **10. Editable NLE Timelines (OpenTimelineIO)** | **`.otio`** + referenced media folder | Studio **Export as OpenTimeline...** or `/remotion-render` skill; import via Studio **File → Import OpenTimeline...** or `npx remotion open-timeline import` | Hand off programmatic edits into DaVinci Resolve / Adobe Premiere Pro for final cutting/grading, or bring NLE timelines into Remotion |
| **11. Embedded Container Metadata** | MP4/MOV ISO tags (`title`, `artist`, `description`, `keywords`, `copyright`, `show`, `season_number`, `episode_id`, etc.) & arbitrary MKV/WebM tags | `--metadata key=value` (repeatable), `metadata: { ... }` in `renderMedia` / `renderMediaOnWeb`, inspect via `npx remotion ffprobe` | Rights management, archival tagging, automated CMS ingestion |
| **12. Live Interactive Browser Video (No Render Required)** | Live React DOM/Canvas | `<Player>` & `<Thumbnail>` from `@remotion/player` | Interactive explainers, web previews, video SaaS tools, custom review portals |

### Critical Non-Video Format Nuances
* **Windows CLI `--props` Gotcha**: On Windows shells (PowerShell/CMD), inline JSON like `--props='{"a":1}'` strips quotes and fails. Always pass a JSON file path instead: `--props=./props.json`.
* **`<Artifact>` Rules**: Must only mount on **one single frame** (e.g., `frame === 0 ? <Artifact ... /> : null`), filenames must be unique, and `Artifact.Thumbnail` uses the render's `imageFormat` regardless of filename extension.
* **GIF Quality & Speed**: GIFs do **not** use parallel encoding (FFmpeg needs all frames to compute a 256-color palette). Use Remotion v4.0.138+ for best palette accuracy, `--every-nth-frame=2` (30fps → 15fps) to slash file size, and `--image-format=png` for transparent GIFs.

---

## 3. Three Creation Modes: Agentic, Interactive Studio & Programmatic

```mermaid
flowchart LR
    A["Agentic Creation\n14 Skills · 6 Plugins · WebMCP"] --> D["React / TypeScript\nVideo Codebase"]
    B["Interactive Editing\nRemotion Studio · remotion.new"] <--> D
    C["Programmatic Data\nJSON · APIs · Zod · calculateMetadata"] --> D
    D --> E["Multi-Format Outputs\nMP4 · ProRes · WebM Alpha · PDF\nPNG/WebP · GIF · WAV/MP3 · SRT · OTIO"]
```

### 3.1 Agentic Video Creation (Skills, Plugins, WebMCP & MCP)
* **14 Official Agent Skills** (`npx remotion skills add`, `npx skills add remotion-dev/skills`, `gh skill install remotion-dev/skills`, or `npx create-video@latest --skills`):
  1. `/remotion-best-practices` — Umbrella skill encompassing all Remotion skills.
  2. `/remotion-create` — Scaffold a new project or composition from natural language.
  3. `/remotion-markup` — Author React video markup, animations, typography, media, effects, audio, video matting.
  4. `/remotion-studio` — Start & open Remotion Studio.
  5. `/remotion-render` — Render videos/stills or export editable OpenTimelineIO (`.otio`) timelines.
  6. `/remotion-maps` — Static/animated maps, routes, markers, Mapbox, MapLibre, MapTiler, GeoJSON, CesiumJS 3D flyovers.
  7. `/remotion-elements` — Discover, install, and insert reusable Elements from Element Libraries.
  8. `/remotion-captions` — Transcription, styling, and subtitle workflows.
  9. `/remotion-interactivity` — Make components visually selectable & editable in Studio.
  10. `/remotion-docs` — Search and fetch current Remotion documentation as Markdown.
  11. `/remotion-multimedia` — Browser/Node multimedia handling and metadata extraction via Mediabunny.
  12. `/remotion-saas` — Architecture for Remotion-powered web apps & SaaS products.
  13. `/remotion-license` — Licensing FAQ, project management, and Stripe checkout via Remotion MCP.
  14. `/remotion-upgrade` — Upgrade Remotion, `@remotion/*`, compatible Mediabunny versions, and Agent Skills in lockstep.
* **6 Official IDE/Agent Plugins** (`/docs/agents/plugins`): **Claude Code**, **Codex (ChatGPT Desktop)**, **Grok Build**, **GitHub Copilot CLI**, **Kimi Code**, **MiniMax Code**.
* **WebMCP Studio Control** (`/docs/agents/webmcp`, v4.0.518+): Exposes live Studio tools to WebMCP-compatible agents (currently ChatGPT Codex; works across regular, detached, deployed, and `remotion.new` Studio modes):
  * Inspect & select items, inspect outlines/geometry & live HTML, read Studio error overlay, duplicate sequences, manage guides & timeline markers, play/pause/seek/zoom/loop/mute, inspect/cancel render jobs, install npm packages (`install_package`), run audio/video transcription, run WebGPU background removal, and restart/shut down Studio server.
* **Skills over MCP (Experimental)**: Streamable HTTP endpoint `https://remotion.dev/mcp` (supported by Claude Beta, GitHub Copilot in VS Code, GitHub Copilot CLI experimental; Remotion currently still recommends installing Agent Skills directly).
* **Agent-Friendly Markdown Docs**: Append `.md` to any Remotion docs URL (e.g., `https://www.remotion.dev/docs/encoding.md`) or send `Accept: text/markdown`.

### 3.2 Interactive Visual Editing (Remotion Studio & `remotion.new`)
* **Two-Way Visual Interactivity** (`/docs/studio/interactivity`, v4.0.475+): Visual edits on the canvas and timeline **write directly back to your TypeScript/React source code** with full Undo/Redo (`Ctrl+Z` / `Ctrl+Shift+Z` / `Ctrl+Y`):
  * Select sequences, props, effects, keyframes, and easing segments (Shift range, Ctrl toggle, marquee drag, `Ctrl+A`, `Ctrl+D` duplicate, `Ctrl+C/V` effects & easings).
  * Canvas manipulation: drag outlines (`style.translate`, Shift to axis-lock), scale edges (`style.scale`), rotate corners (`style.rotate`), adjust `transformOrigin` with auto position compensation, and drag UV-coordinate handles for effects.
  * Timeline keyframes & easing editor: drag keyframes horizontally, edit cubic-bezier/spring easings inline (`Easing.linear`, `Easing.step1`, `Easing.bezier(...)`, `Easing.spring(...)`, `Easing.ease`/`quad`/`cubic`/`back`/`poly(1..3)`), and edit `posterize` via **Keyframe settings...**.
* **Authoring Custom Editable Components (`Interactive.create()` & `InteractivitySchema`)**:
  * Wrap any custom component in `Interactive.create({ Component, schema, layout: 'none' | 'absolute-fill', documentationLink })` to automatically gain timing, cropping, transform controls, and Inspector UI.
  * Reusable built-in schema fragments: `Interactive.baseSchema`, `Interactive.transformSchema`, `Interactive.cropSchema`, `Interactive.textSchema`, `Interactive.captionsSchema`, `Interactive.premountSchema`.
  * *Important distinction:* Use `InteractivitySchema` for component-level Studio timeline/inspector controls (`Interactive.create()` / `createEffect()`); use **Zod schemas** for `<Composition>` `defaultProps` forms!
* **Visual Composition Props Editor** (`/docs/visual-editing`): Automatically infers Inspector controls from `defaultProps` (v4.0.516+) OR renders rich custom forms from Zod schemas including `@remotion/zod-types` (`zColor()`, `zTextarea()`, `zMatrix()`).
* **Timeline Organization**: `<Folder>` (sidebar organization), `<Track>` (group clips on one Studio timeline row), `<Marker>` (frame-anchored review notes/TODOs for humans & agents), **Browse Elements** sidebar panel.
* **Hosted Studio**: Deploy statically to Vercel (`bunx remotion bundle` → `build` dir, with client-side rendering) or deploy on a VPS / Fly.io via Docker (`npx remotion studio --ipv4`, min 2 CPU / 4GB RAM) for server-side team rendering.
* **Zero-Install Browser Studio**: [`remotion.new`](https://remotion.new).

### 3.3 Programmatic & Data-Driven Production
* **Props Resolution Pipeline**:
  1. Static `defaultProps` on `<Composition>` / `<Still>` (validated by optional Zod schema).
  2. Runtime `inputProps` (CLI `--props`, Node API, Lambda/Vercel) shallow-merged over `defaultProps`.
  3. Async `calculateMetadata({ props, defaultProps, abortSignal, compositionId, isRendering })` can fetch external APIs, inspect media durations/sample rates via Mediabunny, and dynamically return updated `props`, `durationInFrames`, `width`, `height`, `fps`, `defaultCodec`, `defaultProResProfile`, `defaultSampleRate`, etc.
* **Batch & Multi-Composition Rendering**:
  * Loop over JSON/CSV/API datasets using `bundle()` + `selectComposition()` + `renderMedia()` (`/docs/dataset-render`).
  * Render every composition in a project at once via `getCompositions()` loop or `npx remotion compositions -q` (`/docs/render-all`).
  * Combine multiple compositions into one master via `<Series>` (`/docs/miscellaneous/snippets/combine-compositions`).

---

## 4. Core Engine Architecture, Timing, Math & Animation Primitives

### 4.1 Deterministic Frame Model
Remotion renders every frame independently and potentially out-of-order across parallel browser tabs or Lambda workers. **Every visual state MUST be a pure function of `useCurrentFrame()`** (never CSS `animation`, `transition`, `@keyframes`, `setTimeout`, or `Math.random()`).

### 4.2 Core Components & Hooks (`remotion`)
* **Structure**: `<Composition>`, `<Still>`, `<Folder>`, `<AbsoluteFill>`, `<Sequence>` (`from`, `durationInFrames`, `trimBefore`, `premountFor`, `postmountFor`, `layout`, `name`, `showInTimeline`), `<Series>`, `<Track>`, `<Loop>`, `<Freeze>` (can even freeze/resume arbitrary sub-portions of a sequence!), `<Marker>`, `<Artifact>`.
* **Rendering Primitives**: `<Img>` (waits for load before capturing frame), `<AnimatedImage>` (frame-synced GIF, AVIF, animated WebP), `<CanvasImage>` (canvas-backed image accepting `effects`), `<Solid>` (canvas solid rectangle accepting `effects` & `pixelDensity`), `<HtmlInCanvas>` (captures live DOM into `<canvas>` for effects/shaders/2D/WebGL/WebGPU), `<IFrame>` (waits for load).
* **Hooks & Utilities**: `useCurrentFrame()`, `useVideoConfig()`, `useDelayRender()` / `delayRender()` / `continueRender()` / `cancelRender()`, `getInputProps()`, `getRemotionEnvironment()` / `useRemotionEnvironment()`, `useCurrentScale()`, `usePixelDensity()`, `useBufferState()`, `staticFile()`, `getStaticFiles()`, `watchStaticFile()`, `prefetch()`, `random(seed)`.

### 4.3 Animation, Math, Posterization & Multi-FPS Best Practices
* **Interpolation & Springs**:
  * `interpolate(frame, inputRange, outputRange, { extrapolateLeft, extrapolateRight, easing, posterize })`
  * `interpolateColors()` & `@remotion/animation-utils` (`interpolateStyles()`, `makeTransform()`)
  * `spring({ frame, fps, config, durationInFrames, delay, reverse })` + `measureSpring()`
  * `Easing`: `linear`, `step1`, `ease`, `quad`, `cubic`, `poly(n)`, `sin`, `circle`, `exp`, `bounce`, `elastic`, `back(s)`, `bezier(x1,y1,x2,y2)`, `spring(...)`, plus `in`/`out`/`inOut`.
* **Posterization (v4.0.470+)**: Pass `posterize: 3` (e.g., update every 3 frames) to `interpolate()`, `interpolateColors()`, or `interpolateStyles()` for stylized stop-motion / comic / low-FPS motion graphics.
* **Procedural Motion**: `@remotion/noise` (`noise2D`, `noise3D`, `noise4D`) for organic camera shake, floating particles, and wave fields.
* **Frame-Rate-Independent Code (`/docs/multiple-fps`)**: Always multiply seconds by `fps` from `useVideoConfig()` (e.g., `1.5 * fps`, `durationInFrames={3 * fps}`) rather than hardcoding frame counts so one composition cleanly exports at 24, 30, or 60 FPS!
* **Automatic Duration Note**: Remotion cannot auto-infer composition duration from JSX children alone; always compute dynamic duration inside `calculateMetadata()` (e.g., from audio/video length or scene sum).

---

## 5. Media Engineering: Video, Audio, Mediabunny, Speed, Pitch & SFX

### 5.1 Choosing the Right Media Component (`/docs/video-tags`)
**Always default to `<Video>` and `<Audio>` from `@remotion/media`** for new projects:

| Component | Engine | Frame-Accurate? | Partial Asset Download? | Best Use / Caveats |
| :--- | :--- | :---: | :---: | :--- |
| **`<Video>` / `<Audio>`** (`@remotion/media`) | Mediabunny + WebCodecs | Yes | Yes | **Default recommended choice.** Supports `effects`, `playbackRate`, `preservePitch`, `toneFrequency`, `headless` + `onVideoFrame`, auto `pauseWhenBuffering`, automatic fallback. *Caveat: Chrome Headless Shell cannot decode HEVC/H.265 server-side.* |
| **`<OffthreadVideo>`** (`remotion`) | Rust + FFmpeg binary | Yes | No | Fallback for codecs Chrome can't decode (e.g., HEVC server-side), HDR automatic `zscale` tone-mapping, and **variable speed ramps** (`accelerated-video` recipe). |
| **`<Html5Video>` / `<Html5Audio>`** (`remotion`) | Native browser tags | No (not guaranteed) | Only if `muted` | Legacy; avoid for new renders unless specifically needed. |

### 5.2 Mediabunny & Format Support (`/docs/mediabunny`)
* Remotion deprecated `@remotion/media-parser` and `@remotion/webcodecs` (Feb 2026) and sponsors/uses **Mediabunny** (MPL-2.0) across `@remotion/media`, `@remotion/media-utils`, Studio, client-side rendering, and `remotion.dev/convert`.
* **Supported Input Containers**: `.mp4`/`.m4v`/`.m4a` (ISOBMFF), `.mov` (QuickTime), `.mkv`, `.webm`, `.ogg`, `.mp3`, `.wav`, `.aac` (ADTS), `.flac`, `.ts` (MPEG-TS), `.m3u8` (HLS VOD playlists).
* **Supported Input Video Codecs**: `avc` (H.264), `hevc` (H.265 — browser preview only, not Chrome Headless Shell), `vp8`, `vp9`, `av1`, **`prores`** (v4.0.487+: install `npx remotion add @mediabunny/prores` and call `registerProresDecoder()`; fastest when cross-origin isolated).
* **Supported Input Audio Codecs**: `aac`, `opus`, `mp3`, `vorbis`, `flac`, PCM (8/16/24/32-bit signed/unsigned/float LE & BE).
* **Matroska (`.mkv`/`.webm`) Distributed Render Caveat**: Extracting mid-video audio from Matroska requires decoding audio from timestamp 0 because container timestamps are millisecond-only. Prefer `.mp4`/`.mov`/`.m4a` inputs on AWS Lambda!
* **CORS Requirement**: Remote assets used by `@remotion/media` must have CORS enabled or be served locally from `public/` via `staticFile()`.

### 5.3 Advanced Video & Audio Techniques
* **Trimming, Delaying, Looping**: `trimBefore`, `trimAfter`, `from`, `durationInFrames`, `loop`.
* **Speed & Pitch**: `playbackRate` (constant per clip) + `preservePitch` (v4.0.538+); `toneFrequency` (`0.01` to `2.0`, constant per clip; supported in preview, SSR, and CSR for `@remotion/media`).
* **Variable Speed Ramps (`/docs/videos/accelerated-video`)**: Not yet supported in `@remotion/media`; accumulate elapsed frames across `0..frame` and render `<Sequence from={frame}><OffthreadVideo trimBefore={Math.round(remappedFrame)} playbackRate={speed(frame)} src="...#disable" /></Sequence>`.
* **Pixel Manipulation & Three.js Video Textures**: Use `<Video headless muted onVideoFrame={(frame) => ...} />` to draw frames onto `<canvas>` / `OffscreenCanvas` (and call `invalidate()` from `useThree()` in R3F v4.0.550+ for Three.js `CanvasTexture`).
* **Audio Sample Rate (`/docs/sample-rate`)**: Defaults to **48,000 Hz (48 kHz)** (YouTube/video broadcast standard). Override via `--sample-rate=44100`, `sampleRate`, or dynamically match input audio via Mediabunny in `calculateMetadata()` (`defaultSampleRate`).
* **Audio Visualization (`@remotion/media-utils`)**: `useAudioData()`, `useWindowedAudioData()`, `getAudioData()`, `getAudioDurationInSeconds()`, `visualizeAudio()` (FFT frequency bars, `optimizeFor: 'accuracy' | 'speed'`), `visualizeAudioWaveform()`, `createSmoothSvgPath()`, `audioBufferToDataUrl()`.

### 5.4 Built-in Sound Effects (`@remotion/sfx`) & Free Audio Resources
* **32 Built-in Royalty-Free SFX** (peak-normalized to **-3 dB**, **no attribution required**, import via `@remotion/sfx` or stream directly from `https://remotion.media/<name>.wav`):
  * *UI & Motion*: `whoosh`, `whip`, `pageTurn`, `uiSwitch`, `mouseClick`, `shutterModern`, `shutterOld`, `ding`
  * *YouTube / Commentary / Meme*: `vineBoom`, `recordScratch`, `dramaticBoomer`, `animeWow`, `boneCrack`, `bruh`, `fah`, `illuminatiConfirmed`, `loadingLag`, `macQuack`, `minecraftHurt`, `nellyAhh`, `ohMyGodVine`, `omgHellNah`, `priceIsRightFail`, `romanceMeme`, `sanctuaryGuardianWhat`, `skedaddle`, `snapchatNotification`, `spongebobFail`, `triggered`, `wilhelmScream`, `windowsXpError`, `yippee`
* **Recommended External SFX Libraries** (cited in official docs): `freesound.org` (CC0), `kenney.nl` (CC0 game/UI), `soundcn.xyz` (UI/interaction), `soundza.com` (15K+ non-AI commercial-free, searchable over MCP!), `dailysounds.org`, and **ElevenLabs SFX** (text-to-SFX).

---

## 6. Visual Effects (92 Presets), Shaders, `<HtmlInCanvas>`, LUTs & Video Matting

### 6.1 The `@remotion/effects` Engine (92 Presets + Custom `createEffect()`)
Effects apply GPU/canvas pixel processing directly to `<Video>`, `<Img>`, `<CanvasImage>`, `<Solid>`, `<AnimatedImage>`, `<Gif>`, `<RemotionRiveCanvas>`, `@remotion/shapes`, and **any HTML/DOM tree wrapped in `<HtmlInCanvas>`** (supports `growBounds` for shadows/blurs extending outside bounds, configurable output size, and drag-and-drop in Studio).

* **Color (21)**: `brightness()`, `contrast()`, `colorCorrection()`, `colorKey()` (greenscreen), `curves()` (RGB/channel spline curves), `duotone()`, `exposure()`, `grayscale()`, `hue()`, `invert()`, `levels()`, `lut()`, `saturation()`, `shadowsHighlights()`, `tint()`, `whiteBalance()`, `vibrance()`, `linearGradient()`, `linearGradientTint()`, `repeatingLinearGradient()`, `thermalVision()`
* **Blur & Shadow (11)**: `blur()`, `lensBlur()`, `linearProgressiveBlur()`, `radialProgressiveBlur()`, `regionBlur()` (selective blur/censoring!), `zoomBlur()`, `dropShadow()`, `longShadows()`, `glow()`, `outline()`, `lightTrail()`
* **Reveal (6)**: `evolve()`, `tear()`, `filmBurn()`, `radialWipe()`, `irisWipe()`, `venetianBlinds()`
* **Transform (5)**: `mirror()`, `scale()`, `tile()`, `uvTranslate()`, `xyTranslate()`
* **Distort (11)**: `barrelDistortion()`, `chromaticAberration()`, `magnify()`, `fisheye()`, `cornerPin()` (perspective screen replacement!), `pageTurn()`, `sphere()`, `cylinder()`, `wave()`, `skew()`, `turbulentDisplace()`
* **Stylize (20)**: `burlap()`, `bevelAlpha()`, `emboss()`, `dotGrid()`, `halftone()`, `noise()`, `noiseDisplacement()`, `paper()`, `roughenEdges()`, `pattern()`, `pixelDissolve()`, `pixelate()`, `linearProgressivePixelate()`, `radialProgressivePixelate()`, `scanlines()`, `speckle()`, `shatter()`, `shine()`, `shrinkwrap()`, `vignette()`
* **Generate (18)**: `lightning()`, `rainFall()`, `snowFall()`, `fractalNoise()`, `contourLines()`, `liquidContours()`, `checkerboard()`, `flannel()`, `halftoneLinearGradient()`, `gridlines()`, `whiteNoise()`, `tvSignalOff()`, `lines()`, `rings()`, `waves()`, `zigzag()`, `lightLeak()`, `starburst()`
* **Custom Effects (`createEffect()`, v4.0.479+)**: Author reusable 2D Canvas, WebGL, or WebGPU effects with `InteractivitySchema` so they appear natively in Studio's Inspector with sliders, color pickers, and keyframes!

### 6.2 `<HtmlInCanvas>` & Custom Shaders (`/docs/html-in-canvas`, `/docs/shaders`)
* Now supported in **stable Chrome** and Remotion's bundled browser!
* Draws any live React DOM element into a `<canvas>` so you can run Canvas 2D filters, WebGL2/WebGPU shaders, distortion effects (`fisheye()`, `pageTurn()`, etc.), motion blur, and lossless client-side rendering directly on HTML/Tailwind UI.
* **Shader Backgrounds**: Apply procedural effects (`halftoneLinearGradient()`, `liquidContours()`, `lightLeak()`, `starburst()`) onto `<Solid width={width} height={height} pixelDensity={usePixelDensity()} />`.
* **Rendering Requirement (Remotion 4.0)**: Pass `--gl=angle` (desktop) or `--gl=swangle` (Lambda/no-GPU) for WebGL2/WebGPU shaders and effects like `colorKey()`, `blur()`, `lightLeak()`. *(Automatic default in Remotion 5.0!)*

### 6.3 Color Grading & LUT Library (`@remotion/luts`)
* Stack adjustments in array order (e.g., `colorCorrection()` → `levels()` → `curves()` → `lut()`).
* **12 Built-in 3D `.cube` LUTs**: `warm`, `cool`, `teal-orange`, `film`, `matte`, `high-contrast`, `black-and-white`, `sepia`, `bleach-bypass`, `day-for-night`, `vintage`, `moody`.
* **Custom `.cube` LUTs**: Pass any `.cube` string to `lut({ content })` or drag-and-drop `.cube` files directly onto clips in Studio (previewable in Studio Assets panel).

### 6.4 Local AI Video Matting / Background Removal (`@remotion/video-matting`, v4.0.523+)
Runs **100% locally via WebGPU + `@huggingface/transformers`** (open-source matting models, zero cloud API cost) in Studio (**Remove background**), programmatically, or via WebMCP agents:
1. **Text Behind Subject**: Layer `original.mp4` → `<Interactive.Div>` bold typography → muted transparent `foreground.webm`.
2. **Cinematic Background Blur / Desaturation**: Apply `blur()` or `colorCorrection()` to base video while placing crisp `foreground.webm` on top.
3. **Virtual Set / Background Replacement**: Place `foreground.webm` over animated `<Solid>` shaders, slides, B-roll, or code screens.
4. **Subject-Only FX**: Apply `glow()`, `dropShadow()`, or warm grade solely to the matted speaker/product layer.

---

## 7. Transitions, Motion Blur, Vector/SVG, Hand-Drawn, 3D, Maps & External Tools

### 7.1 Transitions & Cut Overlays (`@remotion/transitions`)
* **`<TransitionSeries>`** with `<TransitionSeries.Sequence>`, `<TransitionSeries.Transition>` (overlaps scenes and shortens total duration), and **`<TransitionSeries.Overlay>`** (v4.0.415+: overlays light leaks/flashes centered on a cut *without* changing total duration!).
* **21 Built-in Presentations**:
  * *Standard*: `slide()`, `wipe()`, `fade()`, `flip()`, `clockWipe()`, `iris()`, `cube()`, `pushCut()`, `none()`
  * *HTML-in-Canvas Shader Transitions*: `blurSlide()`, `bookFlip()`, `crosswarp()`, `crossZoom()`, `dissolve()`, `dreamyZoom()`, `filmBurn()`, `linearBlur()`, `ripple()`, `swap()`, `zoomBlur()`, `zoomInOut()`
  * *Custom & Audio*: `makeHtmlInCanvasPresentation()`, `useTransitionProgress()`, `linearTiming()`, `springTiming()`, and `addSound(presentation, sfxSrc)` to auto-fire sound effects on every transition.

### 7.2 Motion Blur (`@remotion/motion-blur`)
* **`<HtmlInCanvasMotionBlur>`**: State-of-the-art arbitrary-content motion blur with configurable shutter angle and sample count (also one-click inside Remotion Studio!).
* Also includes `<CameraMotionBlur>` and `<Trail>`.

### 7.3 Vector, Hand-Drawn, Typography & UI Packages
* **`@remotion/shapes`** (MIT): `<Arrow>`, `<Callout>`, `<Circle>`, `<Ellipse>`, `<Heart>`, `<Pie>`, `<Polygon>`, `<Rect>`, `<Spark>`, `<Star>`, `<Triangle>` + matching `make*()` SVG path generators.
* **`@remotion/paths`** (MIT): 20+ functional TypeScript SVG path utilities: `evolvePath()` (draw-on animations), `interpolatePath()` / `interpolatePaths()` (morphing), `cutPath()`, `getPointAtLength()`, `getTangentAtLength()` (move objects along a path!), `warpPath()`, `reversePath()`, `scalePath()`, `translatePath()`, `centerPath()`, `getBoundingBox()`, `getSubpaths()`, `parsePath()`.
* **`@remotion/rough-notation`** (v4.0.490+): 7 Studio-interactive hand-drawn annotation components (`<Box>`, `<Bracket>`, `<Circle>`, `<CrossedOff>`, `<Highlight>`, `<StrikeThrough>`, `<Underline>`) with `progress`, `seed`, `roughness`, `bowing`, `disableMultiStroke`.
* **`@remotion/rounded-text-box`** (v4.0.360+, MIT): `createRoundedTextBox()` creates TikTok/Instagram/YouTube-style smooth rounded multiline SVG text backgrounds.
* **`@remotion/layout-utils`** (MIT): `measureText()`, `fitText()`, `fitTextOnNLines()`, `fillTextBox()` — prevents broken headlines, captions, and thumbnail text across arbitrary string lengths.
* **`@remotion/google-fonts` & `@remotion/fonts`**: Load static or variable Google Fonts (`loadFont('normal', { weights: ['400', '700'], subsets: ['latin'] })` — **always specify weights & subsets!**) or local/URL font files.
* **`@remotion/animated-emoji`** (Google Fonts Animated Emojis, CC BY 4.0), **`@remotion/mac-cursors`** (`<MacOSCursor>` bundled macOS & custom CSS cursors), **`@remotion/gif`**, **`@remotion/tailwind`** & **`@remotion/tailwind-v4`**, **`@remotion/enable-scss`**.

### 7.4 3D Graphics, Maps & External Design Tool Integrations
* **3D with `@remotion/three`** (React Three Fiber):
  * `<ThreeCanvas>` (WebGL) and **`<ThreeWebGPUCanvas>`** (`@remotion/three/webgpu`, v4.0.503+, Three.js `WebGPURenderer` + TSL node materials; requires `three >= 0.167`, `@react-three/fiber >= 9`, React 19; pass `--gl=angle` in v4.0).
  * Drive all 3D motion via `useCurrentFrame()` (never R3F's `useFrame()`!). Supports `.glb`/`.gltf` models, 3D charts/rankings, particle systems, and live video textures (`<Video headless onVideoFrame />`).
  * *Gotcha*: `<Sequence>` inside `<ThreeCanvas>` must set `layout="none"` (default renders a `<div>` which breaks R3F!).
* **2D GPU Graphics with `@remotion/skia`**: `@shopify/react-native-skia` integration (no longer requires `react-native-web`).
* **Maps & Geographic Explainers (`/docs/maps` & `/remotion-maps`)**:
  * **MapLibre GL JS + Turf.js** (open-source, free tiles), Mapbox, MapTiler, GeoJSON, Globe.gl, and **CesiumJS** 3D geographic flyovers.
  * *Critical MapLibre Rules*: Use `useDelayRender()`, set `interactive: false`, `fadeDuration: 0`, `canvasContextAttributes: { preserveDrawingBuffer: true }`, wait for `map.once('idle', () => continueRender(handle))`, and **do NOT call `map.remove()` in React cleanup**!
* **External Animation & Design Tools**:
  * **Adobe After Effects**: Export via Bodymovin JSON → `<Lottie>` (`@remotion/lottie` + `lottie-web`, speed/reverse/metadata; *note: complex AE expressions may be non-deterministic*).
  * **Figma (v4.0.495+)**: Right-click → **Copy as SVG** and paste directly into Remotion Studio (or convert SVG→JSX for code); direct layer copy/paste also works for supported non-image layers.
  * **Rive**: `<RemotionRiveCanvas>` (`@remotion/rive`).
  * **GSAP**: `useGsapTimeline()` (`@remotion/gsap`, builds paused deterministic timeline seeked to `useCurrentFrame()`).
  * **Spline 3D**: Export R3F code *(official docs note Spline's export workflow may have changed—verify before committing)*.
  * **Other JS Ecosystem Libraries Verified in Docs**: D3.js (charts), Code Hike (code transitions), Matter.js (2D physics), Tone.js (procedural music), Anime.js.

---

## 8. Captions, Transcription (4 Engines) & Localization Pipelines

### 8.1 Unified Captions Architecture (`@remotion/captions`)
* Standard `Caption` schema: `{ text, startMs, endMs, timestampMs, confidence }`.
* **Import / Export**: `parseSrt()`, `parseVtt()`, `serializeSrt()`, `serializeVtt()`.
* **TikTok / Shorts Word-by-Word Paging**: `createTikTokStyleCaptions({ captions, combineTokensWithinMilliseconds })` — *important:* `text` tokens must retain leading spaces as word delimiters!
* **Interactive Studio Editing (v4.0.536+)**: Wrap your caption component with `Interactive.create()` + `Interactive.captionsSchema` to edit caption text and page breaks visually in Studio.

### 8.2 Four Supported Transcription Engines
| Package | Where It Runs | Cost / Privacy | Notes |
| :--- | :--- | :--- | :--- |
| **`@remotion/whisper-webgpu`** *(v4.0.518+)* | Local browser & Node.js (WebGPU + Transformers.js) | Free, 100% local | **Recommended local browser/Node option.** No cross-origin isolation needed! |
| **`@remotion/install-whisper-cpp`** | Local machine (C++ binary, CPU/GPU) | Free, 100% local | Cross-platform installer + token-level timestamps; used by `--tiktok` and `--recorder` templates. |
| **`@remotion/openai-whisper`** | Cloud API | OpenAI API pricing | `openAiWhisperApiToCaptions()` normalizes OpenAI Whisper API output to `Caption[]`. |
| **`@remotion/elevenlabs`** *(v4.0.443+)* | Cloud API | ElevenLabs pricing | `elevenLabsTranscriptToCaptions()` & `detectElevenLabsTranscriptFormat()` — pairs seamlessly with ElevenLabs TTS voiceovers! |
| ~~`@remotion/whisper-web`~~ | Browser WASM | *Deprecated* | Requires `SharedArrayBuffer` COOP/COEP headers; **removed in Remotion 5.0** — use `@remotion/whisper-webgpu` instead. |

---

## 9. Official Built-in Elements Catalog (58 Elements) & Element Libraries

An **Element** is a self-contained, source-owned React video component (plus assets & npm deps) installable in one click inside **Studio → Browse Elements**, via `/remotion-elements`, or via CLI:

```bash
npx remotion elements use https://www.remotion.dev/elements/<category>/<slug>/ --composition <composition-id> --yes
```

### Complete Official `remotion.dev/elements` Catalog
* **YouTube (3)**: `youtube-comment-highlight`, `youtube-end-card`, `youtube-subscribe-nudge`
* **Overlays (3)**: `name-lower-third`, `location-lower-third`, `social-safe-zones` *(Shorts/Reels UI safe-zone overlay!)*
* **Captions (5)**: `basic-captions`, `moving-pill-captions`, `popping-word-captions`, `rounded-captions`, `word-highlight-captions`
* **Data Visualization (5)**: `horizontal-bar-chart`, `vertical-bar-chart`, `line-chart`, `pie-chart`, `number-counter`
* **Maps (3)**: `map-flyover`, `spinning-globe`, `watercolor-map`
* **Text Effects (7)**: `circle-marker`, `crossed-off`, `cylinder-text`, `news-article-highlight`, `spinning-text-wheel`, `strike-through`, `text-marker`
* **Storytelling (3)**: `on-screen-messages`, `polaroid-pictures`, `speed-lines`
* **Layouts (2)**: `picture-in-picture-transition`, `slide-to-split-screen`
* **Audio Visualizers (3)**: `mirrored-spectrum`, `oscilloscope`, `waveform-progress`
* **Backgrounds (6)**: `liquid-contours`, `moving-waves`, `moving-zigzags`, `notebook-paper`, `paper-texture`, `rotating-starburst`
* **Commerce / Promo (5)**: `peel`, `product-collection`, `product-discount-callout`, `shine`, `tear`

### Third-Party Element Libraries & Community Kits
* **Studio-Integrated Libraries (`/elements/libraries`)**: **Remotion Elements**, **Remocn**, **Lexington Themes**, **snapcn** (software-style UI video components), **Banger Elements**. You can also build & host a private channel Element Library via `--element-library` + `@remotion/studio-protocol`.
* **Community Component Kits & Automation Skills (`/docs/resources`)**:
  * **Onda** (70 components + 18 transitions), **RemotionUI** (CLI + AI agent indexes), **Remotion Bits**, **SwiftClip** (30 templates), **RenderComp Free** (50 MIT templates), **cliphou.se** (MIT-0 editable templates), **Lexington Motion**, **Quote Shorts**.
  * **`remotion-qa`**: Automated render quality gate around `npx remotion render` + GitHub Action checking sound-off readability, dead air, reading speed, mobile font sizes, and **Shorts/Reels UI overlap**.
  * **`video-shotcraft`**: Agent skill with 106 cinematic product shot recipes, 161 motion previews, and SFX.
  * **`BrewReel`** & **`Aeon`**: Autonomous agent storyboard-to-MP4 skills.

---

## 10. Remotion Recorder, Canvas Capture & Screen/Tutorial Production

### 10.1 Remotion Recorder (`npx create-video@latest --recorder`, 33 Docs Pages)
A full end-to-end JavaScript video production suite built by the Remotion team for tutorial & developer YouTube videos:
* **Multi-Stream Synced Recording**: Records up to **4 independent synced streams** simultaneously (facecam + displays) so layouts can be switched dynamically in post (16:9 YouTube, 1:1 LinkedIn/X, 9:16 vertical) + built-in live loudness meter.
* **Automatic Silence Removal**: Uses Whisper.cpp word timestamps to trim dead air automatically (`0.25s` start / `0.5s` end default padding; adjustable via `startOffset`/`endOffset` or editing transcript).
* **Built-in Editing Features**: Scene layouts, cutting clips, transitions, **B-Roll overlays** (`bRolls` with overlap/transition constraints), **Chapters** (`newChapter` / `stopChapteringAfterThis`), **Endcard**, background music, **Caption & Subtitle export**, external recordings import, Lambda rendering, and an FFmpeg EBU R128 **`loudnorm` audio normalization script**.

### 10.2 Canvas Capture *(Experimental Browser Extension)*
* Records webpage UI micro-interactions at **higher than native display resolution** (ideal for crisp zoomed-in software/SaaS demos).
* Exports **two independently controllable, keyframeable layers**: video + cursor (scale/rotate video, reposition or swap cursor, scale cursor on mouse-down via `remotion.dev/convert`, or open straight in Studio / `remotion.new`).
* **Agentic Shot Setup (WebMCP)**: Exposes `setup_shot` (target viewport, CSS `#selector` with padding, or exact rectangle) + still preview so an AI agent frames the shot and hands off to a human for natural mouse interaction.

### 10.3 Code Hike Template (`--code-hike`)
* Animates smoothly between code snippets with multi-language syntax highlighting, themes, and TypeScript error annotations — the gold standard for coding & engineering YouTube channels.

---

## 11. NLE Interoperability (DaVinci Resolve, Premiere Pro, After Effects, OBS)

Remotion works both as a **standalone end-to-end editor** AND as a **programmable motion-graphics engine** plugged into traditional NLEs:

1. **OpenTimelineIO (`.otio`) Bidirectional Round-Tripping**:
   * **Remotion → DaVinci Resolve / Premiere Pro** (v4.0.544+): Use Studio (**Render dropdown → Export as OpenTimeline...**) or `/remotion-render` skill. Outputs an `.otio` file + referenced media folder (prerendering unsupported dynamic FX while keeping cuts/clips editable). In DaVinci Resolve: `File → Import → Timeline...`.
   * **NLE → Remotion** (v4.0.542+): `File → Import OpenTimeline...` in Studio or `npx remotion open-timeline import my-edit.otio --composition=MyEdit --media-dir=...` (auto-detects FPS & duration; also programmatic via `@remotion/codemods`).
2. **Transparent Alpha Overlays (`/docs/overlay`, `/docs/transparent-videos`)**:
   * **For DaVinci Resolve / Premiere / Final Cut (ProRes 4444 `.mov`)**:
     ```bash
     npx remotion render MyOverlay out/overlay.mov --image-format=png --pixel-format=yuva444p10le --codec=prores --prores-profile=4444
     ```
   * **For OBS / Web Browsers (WebM VP8/VP9 `.webm`)**:
     ```bash
     npx remotion render MyOverlay out/overlay.webm --image-format=png --pixel-format=yuva420p --codec=vp8
     ```
3. **OBS Livestream Stingers & Live Streaming Note (`/docs/miscellaneous/live-streaming`)**:
   * Remotion **cannot** broadcast real-time live streams (deterministic fixed-length architecture only). Instead, use Remotion to pre-render **transparent OBS stinger transitions** (WebM/ProRes alpha), use a transparent web app as an OBS browser source, or use Software Mansion's **Live Compositor** for live React streaming.
4. **Channel Motion Design Systems (`/design-systems`)**:
   * Centralize all channel intros, outros, lower thirds, chapter bumpers, callouts, and thumbnails in one Remotion Studio organized with `<Folder>` and parameterized props. Host statically (Vercel/Netlify/Cloudflare) for instant browser preview/CSR or on a VPS for full ProRes export.

---

## 12. Rendering, Codecs, Quality, Scaling, GPU & Cloud Infrastructure

### 12.1 Codecs, Profiles & Pixel Formats Matrix
* **Video Codecs**: `h264` *(default, universal YouTube)*, `h265` *(HEVC)*, `vp8`, `vp9`, `av1` *(smallest, slowest; unavailable on Lambda & Linux ARM64 GNU)*, `prores`, `h264-mkv`, `h264-ts`, `gif`.
* **ProRes Profiles (`--prores-profile`)**: `proxy` (~45 Mbps), `light` (~102 Mbps), `standard` (~147 Mbps), `hq` *(default, ~220 Mbps)*, **`4444`** (~330 Mbps, **Alpha**), **`4444-xq`** (~500 Mbps, **Alpha**). Tune software ProRes size via `proResBitsPerMacroblock` (v4.0.543+). *Note: ProRes ignores `--crf` and `--video-bitrate`.*
* **Pixel Formats (`--pixel-format`)**: `yuv420p` (standard 8-bit), `yuva420p` (WebM alpha), `yuv422p`, `yuv444p`, `yuv420p10le`, `yuv422p10le`, `yuv444p10le`, `yuva444p10le` (ProRes 4444 10-bit alpha).
* **Color Space (`--color-space`) & HDR Reality Check (`/docs/hdr`)**:
  * Headless Chrome **always renders in sRGB (SDR)**.
  * Use **`--color-space=bt709`** (+ `png` frames if not using shared-memory capture) for the most accurate SDR colors *(becomes default in Remotion 5.0)*.
  * **NEVER set `--color-space=bt2020-ncl`** to "make HDR" — official docs warn this was a mistake that overexposes SDR frames.
  * When embedding HDR camera footage, use `--gl=angle` (with `<Video>`) or `<OffthreadVideo>` automatic `zscale` SDR tone-mapping (`toneMapped={false}` to disable).

### 12.2 Quality, 4K Output Scaling & Performance Engineering
* **Output Scaling (`--scale`, up to `16×`)**: Design in 1080p (`1920×1080`) and render razor-sharp 4K (`3840×2160`) with `--scale=2`! Crisp vector upscaling applies to text, SVGs, high-res images, and `<HtmlInCanvas>`/`<Solid>` when passed `pixelDensity={usePixelDensity()}`. *(Video footage itself cannot gain resolution from upscaling.)*
* **Hardware-Accelerated Encoding (`--hardware-acceleration=if-possible|required|disable`)**:
  * **Windows & Linux**: NVIDIA **NVENC** (`h264_nvenc`, `hevc_nvenc` bundled in Remotion's x64 FFmpeg; requires NVIDIA GPU + driver 525+).
  * **macOS**: Apple **VideoToolbox** (H.264, H.265, ProRes).
  * **CRITICAL GOTCHA**: **`--crf` is incompatible with hardware acceleration!** Passing `--crf` with `--hardware-acceleration=required` throws an error, and with `"if-possible"` silently falls back to CPU software encoding. Always use **`--video-bitrate`** instead of `--crf` when using NVENC/VideoToolbox!
* **Parallel Encoding & Shared-Memory Capture (v4.0.534+)**:
  * Parallel encoding (Chromium renders frames while FFmpeg encodes simultaneously) is **ON by default** (+30–80MB RAM at 1080p; disable via `--disallow-parallel-encoding` only on tight memory).
  * Shared-memory capture (zero-copy Chromium 157 bitmaps → FFmpeg, skipping JPEG/PNG compression) is **auto-enabled on Apple Silicon macOS 15+, Linux x64/ARM64 glibc 2.35+, and Lambda/Cloud Run**, but **NOT on Windows** (Windows still uses JPEG/PNG frame capture, so `--jpeg-quality` or `--image-format=png` directly impacts Windows quality & speed!).
* **GPU Rendering (`--gl`)**:
  * Benefits WebGL (Three.js, Skia, MapLibre/Mapbox), video decoding, 2D Canvas, and CSS `box-shadow`/`text-shadow`/`blur`/`drop-shadow`/gradients.
  * Remotion 4.0 defaults: Desktop WebGL/WebGPU → `--gl=angle` *(watch for memory leaks on very long renders → split into parts)*; Cloud GPU Linux → `--gl=angle-egl`; Lambda/Cloud Run/GitHub Actions/no-GPU → `--gl=swangle`. *(Remotion 5.0 defaults to `angle` with automatic SwiftShader fallback!)*
* **Benchmarking**: Run `npx remotion benchmark` to empirically find optimal `--concurrency` (number of browser tabs or `%` of CPU threads), and `--log=verbose` to list the slowest frames.

### 12.3 Where to Render (Full Infrastructure Comparison)
| Platform | Speed & Scale | Best For | Key Capabilities & Limits |
| :--- | :--- | :--- | :--- |
| **Local CLI / Studio** | Fast (CPU + Windows NVENC / Mac VideoToolbox) | Solo & 2-person teams (zero cloud cost!) | Full codec/format support, `<Artifact>`, ProRes, NVENC, `npx remotion render` / `still`. |
| **AWS Lambda (`@remotion/lambda`)** | **Fastest** (distributed up to **200× concurrency**; 80s video in 15s, 2hr video in 12min) | High-volume automation, long videos, SaaS | From ~\$0.01/min AWS compute, webhooks, streaming, cost estimation, S3 expiration, Node/Python/Go/PHP/Ruby clients, Apple Emoji. CPU-only (`swangle`), 15-min timeout, no AV1. |
| **Vercel Sandbox (`@remotion/vercel`)** | Single VM, easiest cloud setup | Vercel/Next.js apps needing simple cloud offload | Ephemeral Linux VM + Vercel Blob, detached polling (`detached: true`), no AWS IAM setup. CPU-only, no distributed chunking. |
| **Client-Side (`@remotion/web-renderer`)** | Zero server cost (runs in user's browser, stable v4.0.491+) | Hosted Studio, lightweight web video tools | WebCodecs + Mediabunny (MP4/WebM/MKV/MOV + WAV/MP3/AAC/OGG/FLAC + stills). Chrome 94+/Firefox 130+/Safari 26+. CSS subset limits *unless* HTML-in-canvas capture is enabled. No transparent ProRes yet. |
| **Docker / VPS / Node.js / Bun / Cloud GPU EC2 / Azure Container Apps** | Cheapest per-render at continuous high volume | Self-hosted render farms, GPU-heavy Three.js/shader pipelines | Full control, `FROM node:22-bookworm-slim` + `npx remotion browser ensure`; EC2 `g4dn.xlarge` guide (~$375/mo); GitHub Actions supported (`--gl=swangle` in v4.0). |
| **GCP Cloud Run (`@remotion/cloudrun`)** | Single instance | GCP-only teams | **Alpha / minimal active dev**; no distributed rendering, no `<Artifact>` support. |
| **Cloudflare Containers** | Single container | Experimental | PoC demo only (not production-ready). |
| **Edge Functions (Vercel Edge / CF Workers)** | **Not possible** | — | Blocked by no `fs`, 10ms–30s limits, 4–5MB code cap, 128MB RAM (Remotion wants 2GB+). |

---

## 13. Embedding, Multi-Framework Apps, Testing & AI SaaS Compilation

* **Embedding in Any Stack**:
  * **React / Next.js / React Router 7**: Official templates + `@remotion/player` (`<Player>`, `<Thumbnail>`).
  * **Brownfield Integration (`/docs/brownfield`)**: Drop a `remotion/` folder (`Root.tsx`, `Composition.tsx`, `index.ts` calling `registerRoot()`) into any existing Vite/Next/Node app.
  * **Non-React Frameworks**: Official guides for **Angular**, **Vue**, and **Svelte** (mount `<Player>` via `react-dom/client` wrapper + `"jsx": "react"`).
  * **Desktop Apps (`--electron`)**: Official Electron Forge + Vite template — prebuild bundle at package time, invoke `renderMedia()` in main process over IPC, unpack compositor binaries out of `app.asar` via `binariesDirectory`, pre-fetch Chrome Headless Shell via `ensureBrowser()`.
  * **React Native**: Officially **not planned** (per-frame re-render overhead incompatible with RN architecture).
* **`<Player>` Performance Best Practices**:
  * Never store `timeupdate` frame state in the same parent component that renders `<Player>` (causes full player re-renders every frame!) — isolate controls in a sibling component sharing `playerRef`.
  * Prevent playback flicker via `@remotion/media` (auto `pauseWhenBuffering`), `<Sequence premountFor={...}>`, and `@remotion/preload` (`preloadVideo`, `preloadAudio`, `preloadImage`, `preloadFont`).
* **AI Prompt-to-Motion-Graphics SaaS & JIT Compilation (`/docs/ai/dynamic-compilation`)**:
  * Transpile LLM-generated TSX strings in the browser using `@babel/standalone`, strip `import` statements, and execute with `new Function('React', 'AbsoluteFill', 'useCurrentFrame', ...)` to preview live in `<Player>` (full starter: `--prompt-to-motion-graphics`; upcoming official in-browser compiler: **Remotion SDK** — `@remotion/sdk`, `@remotion/browser-bundler`, `@remotion/codemods`).
* **Automated Testing (`/docs/testing`)**:
  * Unit/snapshot test any frame deterministically using **Bun + Happy DOM** or **React Testing Library** with `<Thumbnail frameToDisplay={10} noSuspense />` + `renderToString()`, and **Playwright** for full browser E2E tests.

---

## 14. Complete Official Packages & Templates Inventory

### Official NPM Packages (50+ Maintained Packages)
* **Core & CLI**: `remotion`, `@remotion/cli`, `@remotion/bundler`, `@remotion/renderer`, `@remotion/studio`, `@remotion/studio-protocol`, `@remotion/player`, `@remotion/web-renderer`, `@remotion/preload`, `@remotion/zod-types`, `@remotion/eslint-config`, `@remotion/eslint-plugin`, `@remotion/licensing`
* **Media, Audio & Captions**: `@remotion/media`, `@remotion/media-utils`, `@remotion/sfx`, `@remotion/captions`, `@remotion/whisper-webgpu`, `@remotion/install-whisper-cpp`, `@remotion/openai-whisper`, `@remotion/elevenlabs`, `@remotion/gif` *(deprecated: `@remotion/media-parser`, `@remotion/webcodecs`, `@remotion/whisper-web`)*
* **Effects, Motion & Graphics**: `@remotion/effects`, `@remotion/luts`, `@remotion/light-leaks`, `@remotion/starburst`, `@remotion/video-matting`, `@remotion/transitions`, `@remotion/motion-blur`, `@remotion/animation-utils`, `@remotion/shapes`, `@remotion/paths`, `@remotion/rough-notation`, `@remotion/rounded-text-box`, `@remotion/layout-utils`, `@remotion/noise`, `@remotion/animated-emoji`, `@remotion/mac-cursors`, `@remotion/three`, `@remotion/skia`, `@remotion/lottie`, `@remotion/rive`, `@remotion/gsap`
* **Fonts & Styling**: `@remotion/google-fonts`, `@remotion/fonts`, `@remotion/tailwind`, `@remotion/tailwind-v4`, `@remotion/enable-scss`
* **Cloud & Experimental SDK**: `@remotion/lambda`, `@remotion/vercel`, `@remotion/cloudrun`, `@remotion/sdk`, `@remotion/browser-bundler`, `@remotion/codemods`

### Official Templates (`npx create-video@latest --<flag>`)
* **20 Free Templates**: `blank`, `hello-world`, `tiktok`, `audiogram`, `music-visualization`, `code-hike`, `overlay`, `still`, `recorder`, `three`, `skia`, `prompt-to-video`, `prompt-to-motion-graphics`, `element-library`, `render-server`, `next`, `vercel`, `react-router`, `electron`, `stargazer`.
* **3 Paid Store Templates**: **Editor Starter** (80+ feature flags full web NLE), **Watercolor Map**, **`<Timeline />`**.
* **Free Web Utilities**: `remotion.new` (browser Studio), `remotion.dev/convert` (offline WebCodecs converter + Canvas Capture cursor burner), `remotion.media` (free CDN test assets & SFX).

---

## 15. YouTube Channel Architecture Playbooks (By Channel Type)

Other AI agents can copy these proven architecture blueprints directly:

### Playbook A — Tech, Coding & AI Tutorial Channel
* **Stack**: `--recorder` (synced facecam + screen + Whisper silence removal) OR **Canvas Capture** (high-DPI UI closeups with separate keyframeable cursor) + `--code-hike` + `@remotion/mac-cursors` + `@remotion/rough-notation` + `@remotion/sfx` (`mouseClick`, `uiSwitch`, `whoosh`).
* **Outputs**: 4K H.264 MP4 (`--scale=2` or native 4K), `chapters.txt` + `captions.srt` via `<Artifact>`, matching thumbnail via `<Still>`, and optional PDF cheat-sheet lead magnet via `--image-format=pdf`.

### Playbook B — Video Essays, Documentary, History & Geopolitics
* **Stack**: **MapLibre GL + Turf.js** (or CesiumJS 3D flyovers via `/remotion-maps`) + official Elements (`news-article-highlight`, `location-lower-third`, `polaroid-pictures`, `map-flyover`) + `@remotion/rough-notation` + `@remotion/video-matting` (text behind narrator) + `@remotion/luts` (`film`/`moody`/`vintage`) + `lightLeak()` cut overlays.
* **NLE Handoff**: Export `.otio` timeline or ProRes 4444 overlays into DaVinci Resolve for final narrative polish & audio mastering.

### Playbook C — Data, Finance, Sports & Top-N Ranking Channels
* **Stack**: `calculateMetadata()` fetching live APIs/JSON + `@remotion/three` / `<ThreeWebGPUCanvas>` (3D rankings, GLB models) or D3.js + official data Elements (`horizontal-bar-chart`, `line-chart`, `number-counter`, `pie-chart`) + dataset batch-render script.
* **Outputs**: Automated daily/weekly episodes + matching `<Still>` thumbnails + X/Community preview GIFs (`--codec=gif --every-nth-frame=2`).

### Playbook D — Faceless AI Story, News & YouTube Shorts Automation
* **Stack**: `--prompt-to-video` or custom LLM script → ElevenLabs TTS + `@remotion/elevenlabs` (or `@remotion/whisper-webgpu`) → `createTikTokStyleCaptions()` + `@remotion/rounded-text-box` + `social-safe-zones` Element + `@remotion/sfx` + `remotion-qa` pre-upload gate.
* **Scaling**: Render locally with Windows NVENC (`--hardware-acceleration=if-possible --video-bitrate=...`) or burst to `@remotion/lambda` (200× concurrency).

### Playbook E — Podcast, Interview & Music Channels
* **Stack**: `--audiogram` / `--music-visualization` + `@remotion/media-utils` (`visualizeAudio()`, `visualizeAudioWaveform()`) + official audio Elements (`mirrored-spectrum`, `oscilloscope`, `waveform-progress`) + Whisper captions.
* **Multi-Format Single Source**: Export 16:9 full YouTube episode + 9:16 vertical highlight Shorts + standalone `MP3`/`WAV` podcast RSS audio (`--codec=mp3` or `--separate-audio-to`) + `.srt` transcript.

### Playbook F — Talking-Head / Traditional NLE Hybrid Channel
* **Stack**: Build a **Channel Motion Design System** (`--overlay` + custom `Interactive.create()` components + official YouTube Elements: `youtube-subscribe-nudge`, `youtube-comment-highlight`, `youtube-end-card`, `name-lower-third`).
* **Workflow**: Editors customize text/colors visually in Remotion Studio (local or hosted), export **ProRes 4444 alpha `.mov`** or **`.otio`**, and drop directly into DaVinci Resolve / Premiere Pro.

---

## 16. Advanced Troubleshooting, Platform Gotchas & Remotion 5.0 Roadmap

### 16.1 Rapid Troubleshooting Diagnostic Table
| Symptom / Error | Root Cause | Exact Fix |
| :--- | :--- | :--- |
| **Flickering / blank frames / wrong animation state** | CSS `animation`, `transition`, `@keyframes`, or `setTimeout` | Remove all CSS/timer animations; drive 100% of motion from `useCurrentFrame()`. |
| **`Failed to acquire WebGL2 context`** | Headless Chrome lacks GPU backend in v4.0 | Pass `--gl=angle` (desktop), `--gl=angle-egl` (Linux cloud GPU), or `--gl=swangle` (Lambda / CI / no GPU). |
| **NVENC ignored or errors when `--crf` set** | Hardware encoders reject CRF | Remove `--crf` and specify `--video-bitrate` (e.g., `12M`) alongside `--hardware-acceleration=if-possible`. |
| **`SIGKILL` (Compositor or FFmpeg killed)** | Out of RAM (OOM) | Lower `--concurrency`, set lower `offthreadVideoCacheSizeInBytes`, pass `--disallow-parallel-encoding`. |
| **`Timed out evaluating page function`** | Browser hung from CPU/RAM overload or infinite loop | Lower `--concurrency`, increase `--timeout`, audit JS loops with `--log=verbose --concurrency=1`. |
| **`delayRender()` timeout on Google Fonts** | Calling `loadFont()` with no args downloads every weight & subset | Always pass explicit `weights` & `subsets`: `loadFont('normal', { weights: ['400', '700'], subsets: ['latin'] })`. |
| **`delayRender()` timeout on Pexels URLs** | Pexels rate-limits burst requests (especially Lambda) | Use `@remotion/media` `<Video>` and mirror stock footage to local `public/` or S3. |
| **`defaultProps too big - could not serialize`** | Props payload exceeds ~256MB serialization limit | Pass slim URLs/IDs in `defaultProps`; fetch audioData/buffers inside the component. |
| **Rendered video has no sound** | VS Code / Grok Build preview player mutes by default; or audio unmounted | Verify in VLC / Windows Media Player; check `volume > 0` and `<Sequence>` frame range. |
| **Windows CLI `--props` JSON syntax error** | PowerShell/CMD strips quotes in inline JSON | Write props to a file and pass `--props=./props.json`. |
| **Render stuck indefinitely** | Unresolved `delayRender()` without `cancelRender()` or wrong Chrome binary | Never set `--browser-executable` to full Chrome; run `npx remotion browser ensure` for Chrome Headless Shell; call `cancelRender(err)` on catch. |
| **Long `--gl=angle` render crashes** | Known Chromium ANGLE memory leak on long renders | Split very long renders into segments/chunks or render via Lambda. |

### 16.2 Platform Requirements & Version Hygiene
* **Pin Exact Versions**: Always install `remotion` and all `@remotion/*` packages with `--save-exact` (no `^` caret!) and match the exact version across every package. Use `npx remotion add <pkg>`, `npx remotion versions`, and `npx remotion upgrade` (also syncs Mediabunny & Agent Skills).
* **OS / Runtime**: Node.js 16+ or Bun 1.0.3+ (`remotionb` for Bun CLI); Windows x64 (with bundled NVIDIA NVENC), macOS 15 Sequoia+, Linux glibc 2.35+ (Amazon Linux 2023 ARM64 supported; x64 AL2023, Alpine Linux, and NixOS unsupported).

### 16.3 Remotion 5.0 Upcoming Changes to Future-Proof For
* **`--gl=angle` becomes default** (with automatic SwiftShader fallback; Lambda/Cloud Run stay `swangle`).
* **`--color-space=bt709` becomes default** (replaces `bt601`).
* **Stricter APIs**: Unknown CLI flags exit with error code 1; `selectComposition()` and `getCompositions()` require `inputProps`; `@remotion/google-fonts` `loadFont()` requires non-empty `weights` and `subsets`.
* **Removals**: `@remotion/whisper-web` removed (use `@remotion/whisper-webgpu`).
* **Licensing in v5.0**: Contractors & founders explicitly count toward the 4-person Company License threshold (our 2-person team remains **100% Free License** — pass `"free-license"` as the license key when upgrading to v5.0).
