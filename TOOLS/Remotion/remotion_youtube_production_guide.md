# Remotion for YouTube Video Production — Complete Capability Guide

*Compiled by crawling [`https://www.remotion.dev/`](https://www.remotion.dev/) (Level 0), 37 linked content/docs pages (Level 1), and 65 deep documentation and template pages (Level 2) as of December 2026 (Remotion v4.0.550+).*

> [!TIP]
> **Pricing & Licensing TL;DR for YouTube Channels:** Remotion is **100% free** with **all features included** and **unlimited commercial use** (including monetization, client work, and automated/cloud rendering) for **solo creators** and **teams/companies of up to 3 people**—no Remotion account or license key required. A paid Company License only applies to for-profit organizations with **4+ total headcount**.

---

## 1. Three Ways to Produce Videos in Remotion

In 2026, Remotion is no longer "code-only." You can mix three workflows seamlessly in the same project:

```mermaid
flowchart LR
    A["Agentic Creation\n(AI Skills, Plugins, WebMCP)"] --> D["React / TypeScript\nVideo Codebase"]
    B["Interactive Editing\n(Remotion Studio / remotion.new)"] <--> D
    C["Programmatic Data\n(JSON, APIs, Zod Props)"] --> D
    D --> E["Outputs\nMP4 / ProRes / WebM Alpha /\nThumbnails / SRT / OTIO"]
```

### 1.1 Agentic Video Creation (Prompt → Editable Video)
* **Official Agent Skills** (`npx remotion skills add` or `npx skills add remotion-dev/skills` or `npx create-video@latest --skills`): 14 maintained skills that teach coding agents modern Remotion best practices:
  * `/remotion-best-practices` (all-in-one umbrella skill)
  * `/remotion-create` (scaffold projects & compositions from a prompt)
  * `/remotion-markup` (animations, typography, effects, audio, video matting)
  * `/remotion-studio` (launch & open preview)
  * `/remotion-render` (render videos, stills, or export `.otio` timelines)
  * `/remotion-maps` (Mapbox, MapLibre, MapTiler, GeoJSON, CesiumJS 3D geographic flyovers)
  * `/remotion-elements` (discover & install reusable Elements)
  * `/remotion-captions` (transcription, styling, subtitle workflows)
  * `/remotion-interactivity` (make code visually editable in Studio)
  * `/remotion-docs`, `/remotion-multimedia` (Mediabunny), `/remotion-saas`, `/remotion-license`, `/remotion-upgrade`
* **Official Coding Agent Plugins** (`/docs/agents/plugins`): Maintained plugins for **Claude Code**, **Codex (ChatGPT Desktop App)**, **Grok Build**, **GitHub Copilot CLI**, **Kimi Code**, and **MiniMax Code**.
* **WebMCP Integration**: Lets AI agents control Remotion Studio directly (including invoking Studio features like WebGPU background removal) and frame shots in Canvas Capture.
* **Agent-Friendly Docs**: Append `.md` to any Remotion docs URL (e.g., `remotion.dev/docs/agents.md`) or send `Accept: text/markdown` to fetch raw Markdown.

### 1.2 Interactive Visual Editing (Remotion Studio & `remotion.new`)
* **Two-Way Visual Interactivity** (`/docs/studio/interactivity`): Select, drag, scale, rotate, adjust transform origin, crop, trim, marquee-select, copy/paste effects, and drag keyframes & cubic-bezier/spring easing curves directly on the canvas and timeline—**and Studio writes every edit cleanly back to your React source code** with full Undo/Redo.
* **Visual Props Inspector** (`/docs/visual-editing`): Edit text, numbers, booleans, arrays, colors (`zColor`), multi-line text (`zTextarea`), and matrices (`zMatrix`) in a form sidebar automatically inferred from `defaultProps` or defined via Zod schemas.
* **Timeline Markers** (`<Marker>`): Drop review comments and TODOs on specific frames for yourself, your editor, or an AI agent.
* **Browse Elements Panel**: Discover, preview, and one-click install reusable video building blocks from Element Libraries directly inside Studio.
* **Zero-Install Playground**: [`remotion.new`](https://remotion.new) lets you try Remotion Studio directly in the browser without installing Node.js.
* **Hosted Team Studio**: Deploy Studio statically to Vercel/Netlify/Cloudflare (with client-side rendering) or on a VPS so non-technical team members can tweak props and export assets via a browser URL.

### 1.3 Programmatic & Data-Driven Video Production
* **Full Web Stack as Video Engine**: Build scenes using React, TypeScript, HTML, CSS, Tailwind CSS (v3 & v4), SCSS, SVG, Canvas, WebGL, WebGPU, and `<HtmlInCanvas>`.
* **Core Primitives**: `<Composition>`, `<Still>`, `<Sequence>`, `<Series>`, `<Track>`, `<Loop>`, `<Freeze>`, `<AbsoluteFill>`, `useCurrentFrame()`, `useVideoConfig()`, `spring()`, `interpolate()`, `interpolateColors()`, `Easing`, deterministic `random()`.
* **Dynamic Metadata & Data Fetching** (`calculateMetadata()`): Fetch external APIs (e.g., GitHub stats, stock prices, sports scores, CMS entries) and dynamically calculate video duration, width/height (e.g., 16:9 YouTube vs. 9:16 Shorts from one component), and props before rendering.
* **Dataset Batch Rendering** (`/docs/dataset-render`): Loop over a JSON/CSV dataset to automatically render dozens or thousands of customized videos, localized variants, or channel promos.

---

## 2. Visual Effects, Motion Graphics & Post-Production

### 2.1 Built-in Effects Engine (`@remotion/effects` — 92 Presets + Custom Shaders)
Apply effects via the `effects={[...]}` prop or drag-and-drop in Studio onto `<Video>`, `<Img>`, `<CanvasImage>`, `<Solid>`, `<AnimatedImage>`, `<Gif>`, `<RemotionRiveCanvas>`, `@remotion/shapes`, or **any HTML/React UI wrapped in `<HtmlInCanvas>`**. You can also author custom effects with `createEffect()`.

| Category | Count | Notable Presets for YouTube Production |
| :--- | :---: | :--- |
| **Color** | 21 | `colorCorrection()`, `levels()`, `curves()` (RGB/channel S-curves), `lut()`, `colorKey()` (greenscreen), `exposure()`, `whiteBalance()`, `vibrance()`, `shadowsHighlights()`, `duotone()`, `tint()`, `thermalVision()` |
| **Blur & Shadow** | 11 | `blur()`, `lensBlur()`, `linearProgressiveBlur()`, `radialProgressiveBlur()`, `regionBlur()` (censor/focus areas!), `zoomBlur()`, `dropShadow()`, `longShadows()`, `glow()`, `outline()`, `lightTrail()` |
| **Reveal** | 6 | `evolve()`, `tear()`, `filmBurn()`, `radialWipe()`, `irisWipe()`, `venetianBlinds()` |
| **Transform** | 5 | `mirror()`, `scale()`, `tile()`, `uvTranslate()`, `xyTranslate()` |
| **Distort** | 11 | `chromaticAberration()`, `fisheye()`, `barrelDistortion()`, `magnify()` (UI callouts!), `cornerPin()` (screen replacements!), `pageTurn()`, `sphere()`, `cylinder()`, `wave()`, `skew()`, `turbulentDisplace()` |
| **Stylize** | 20 | `vignette()`, `halftone()`, `scanlines()`, `pixelate()`, `region/progressive pixelate`, `pixelDissolve()`, `shatter()`, `shine()`, `paper()`, `roughenEdges()`, `emboss()`, `bevelAlpha()`, `dotGrid()`, `noise()` |
| **Generate** | 18 | `lightLeak()`, `lightning()`, `rainFall()`, `snowFall()`, `fractalNoise()`, `contourLines()`, `liquidContours()`, `gridlines()`, `tvSignalOff()`, `starburst()`, `rings()`, `waves()`, `whiteNoise()` |

### 2.2 Color Grading & LUT Library (`@remotion/luts`)
* Stack primary adjustments (`colorCorrection()`, `levels()`, `curves()`) before a final LUT grade (`lut()`).
* **12 Built-in 3D `.cube` LUTs**: `warm`, `cool`, `teal-orange`, `film`, `matte`, `high-contrast`, `black-and-white`, `sepia`, `bleach-bypass`, `day-for-night`, `vintage`, `moody`.
* **Custom `.cube` LUTs**: Drag any `.cube` file from your computer or Studio's Assets panel straight onto a video clip.

### 2.3 Local AI Background Removal / Video Matting (`@remotion/video-matting`)
Separates video into opaque background + transparent foreground layers **locally via WebGPU & Transformers.js** (no green screen or cloud API needed):
* **Text Behind Subject**: Place bold kinetic typography *between* the original video and the matted foreground (`foreground.webm`).
* **Shallow Depth-of-Field / Background Blur**: Blur, darken, or desaturate the background while keeping the speaker razor-sharp.
* **Background Replacement**: Drop yourself onto custom animated backgrounds, slides, or code views.
* **Subject-Only FX**: Apply `glow()`, `dropShadow()`, or warm color correction to *only* the speaker or product.
* Triggerable in one click inside Studio (**Remove background**), programmatically, or via AI agents through WebMCP.

### 2.4 Scene Transitions, Overlays & Motion Blur
* **Transitions (`@remotion/transitions` `<TransitionSeries>`)** — 20+ built-in presentations:
  * Standard: `slide()`, `wipe()`, `fade()`, `flip()`, `clockWipe()`, `iris()`, `cube()`, `pushCut()`, `none()`
  * HTML-in-Canvas Shader Transitions: `blurSlide()`, `bookFlip()`, `crosswarp()`, `crossZoom()`, `dissolve()`, `dreamyZoom()`, `filmBurn()`, `linearBlur()`, `ripple()`, `swap()`, `zoomBlur()`, `zoomInOut()`
  * **Audio-Synced Transitions**: Wrap any transition presentation with an `addSound()` helper to trigger whooshes/impacts automatically on cuts.
  * **Non-Shortening Overlays (`<TransitionSeries.Overlay>`)**: Place `lightLeak()` or flash overlays across a cut point *without* shortening total timeline duration.
* **Motion Blur (`@remotion/motion-blur`)**: Wrap any fast-moving element in `<HtmlInCanvasMotionBlur>` (configurable shutter angle & samples, one-click button in Studio).

### 2.5 Vector, Hand-Drawn, 3D, Maps & External Animation Ecosystems
| Package / Integration | What It Unlocks for YouTube |
| :--- | :--- |
| **`@remotion/shapes` & `@remotion/paths`** | Programmatic SVG arrows, callouts, pies, stars, sparks + `evolvePath()` (draw-on lines), `interpolatePath()` (shape morphing), `cutPath()`, `warpPath()`. |
| **`@remotion/rough-notation`** | Hand-drawn marker highlights, circles, boxes, and brackets—ideal for video essays, news headline callouts, and educational explainers. |
| **`@remotion/three`** | Frame-accurate **Three.js / React Three Fiber** 3D graphics, `.glb`/`.gltf` model animations, 3D bar/ranking charts, and mapping videos onto 3D surfaces. |
| **`@remotion/skia`** | High-performance 2D canvas/shader rendering via React Native Skia. |
| **`@remotion/lottie`** | Import **Adobe After Effects** animations exported via Bodymovin JSON (supports speed control, reverse playback, metadata). |
| **`@remotion/rive` & `@remotion/gsap`** | Render Rive interactive graphics (`<RemotionRiveCanvas>`) and deterministic frame-synced **GSAP timelines** (`useGsapTimeline()`). |
| **`@remotion/animated-emoji` & `@remotion/mac-cursors`** | Google Fonts Animated Emojis (CC BY 4.0) and crisp macOS/custom CSS cursors for software tutorials & reaction edits. |
| **`@remotion/layout-utils` & `@remotion/google-fonts`** | `fitText()`, `fitTextOnNLines()`, `fillTextBox()`, `measureText()` + programmatic Google Fonts & local font loading so titles and thumbnails never break or overflow. |
| **Maps & Data Viz** | `/remotion-maps` skill (Mapbox, MapLibre, MapTiler, GeoJSON, CesiumJS 3D flyovers), D3.js charts, Globe.gl, Matter.js physics, Tone.js music. |

---

## 3. Captions, Audio, Voice & Sound Design

### 3.1 End-to-End Captions & Subtitles (`@remotion/captions`)
* **4 Transcription Engines Built In**:
  1. `@remotion/whisper-webgpu`: Local browser/Node.js transcription via WebGPU + Transformers.js (free, private).
  2. `@remotion/install-whisper-cpp`: Local cross-platform `whisper.cpp` installer & transcriber with token-level timestamps.
  3. `@remotion/openai-whisper`: Convert OpenAI Whisper API responses to Remotion `Caption[]`.
  4. `@remotion/elevenlabs`: Convert ElevenLabs Speech-to-Text responses to Remotion `Caption[]`.
* **YouTube Shorts / TikTok Word-by-Word Captions**: `createTikTokStyleCaptions()` automatically groups tokens into timed pages with per-word highlight timestamps.
* **Import, Interactive Edit & Export**: Import `.srt`/`.vtt` (`parseSrt`, `parseVtt`), edit caption text and page breaks visually inside Studio (`Interactive.captionsSchema`), style with full CSS/HTML or Element presets, and export either burned-in or as `.srt`/`.vtt` (`serializeSrt`, `serializeVtt`).

### 3.2 Audio Mixing, Visualization & Built-in SFX
* **Unified Media Components (`@remotion/media`)**: `<Video>` and `<Audio>` support local files (`staticFile()`), remote URLs, HLS playlists, ProRes decoding, frame-accurate trimming (`trimBefore`), looping, animated volume fades/ducking, playback speed (`playbackRate` with `preservePitch`), pitch shifting (`toneFrequency`), and jump cuts without remounting.
* **32 Built-in Royalty-Free Sound Effects (`@remotion/sfx`)**: Normalized to -3 dB peak, usable with **zero attribution** via NPM or CDN (`remotion.media`):
  * *Motion / UI*: `whoosh`, `whip`, `pageTurn`, `uiSwitch`, `mouseClick`, `shutterModern`, `shutterOld`, `ding`
  * *YouTube / Meme / Reaction*: `vineBoom`, `recordScratch`, `dramaticBoomer`, `animeWow`, `bruh`, `boneCrack`, `minecraftHurt`, `windowsXpError`, `priceIsRightFail`, `spongebobFail`, `wilhelmScream`, `loadingLag`, `skedaddle`, `yippee`, etc.
* **Audio Visualizers (`@remotion/media-utils`)**: `visualizeAudio()`, `visualizeAudioWaveform()`, `useAudioData()`, and `useWindowedAudioData()` for podcasts, audiograms, and music channels.
* **Audio-Only Export**: Render clean `mp3`, `aac`, or `wav` mixes directly via CLI, Node.js, Lambda, or Vercel.

---

## 4. YouTube-Specific Production Workflows & NLE Interoperability

### 4.1 Hybrid Workflow with DaVinci Resolve, Premiere Pro & After Effects
You don't have to replace your traditional NLE—Remotion plugs directly into it:
* **OpenTimelineIO (`.otio`) Round-Tripping** (`/docs/opentimeline/import` & `/docs/opentimeline/export`):
  * **Import into Remotion**: `File → Import OpenTimeline...` in Studio or `npx remotion open-timeline import my-edit.otio` to bring an NLE timeline into Remotion as an editable composition (auto-detects FPS & duration).
  * **Export to DaVinci Resolve / Premiere Pro**: Export a Remotion composition as an `.otio` folder + referenced media via Studio or `/remotion-render` so you can finish cutting/grading in DaVinci Resolve (`File → Import → Timeline...`) or Premiere Pro.
* **Transparent Overlays (`--overlay` template & `/docs/transparent-videos`)**: Render lower thirds, subscribe animations, callouts, and channel stingers with an alpha channel—either **ProRes 4444 (`.mov`)** for DaVinci/Premiere/Final Cut or **WebM VP8/VP9 (`yuva420p`)** for OBS/browsers.
* **Channel Motion Design System** (`/design-systems`): Keep all your channel's intros, outros, lower thirds, chapter cards, callout boxes, and thumbnail templates in one organized Studio folder tree with form-editable props.

### 4.2 Programmatic Thumbnails, Chapters & Sidecar Files
* **YouTube Thumbnails via `<Still>`** (`/docs/stills`): Share the exact same fonts, color system, and React components between your videos and thumbnails. Batch-render A/B test thumbnail variants (`png`, `jpeg`, `webp`, or `pdf`) via `npx remotion still` or `renderStill()`.
* **Automatic Chapters, Subtitles & Credits via `<Artifact>`** (`/docs/artifacts`): Emit extra files automatically alongside every video render—e.g.:
  * `captions.srt` (ready to upload to YouTube Studio)
  * `chapters.txt` (formatted `00:00 Intro` timestamps computed directly from your `<Series>`/`<Sequence>` durations!)
  * `CREDITS.txt` (auto-generated asset attribution list)

### 4.3 Tech Tutorials, Screen Recording & AI Video Pipelines
* **Code Hike Template (`--code-hike`)**: Smoothly animate between code snippets with syntax highlighting, themes, and TypeScript error annotations.
* **Remotion Recorder (`--recorder`)**: Record webcam + screen, auto-generate captions, and layer background music end-to-end in JavaScript.
* **Canvas Capture** *(Experimental / Coming Soon)*: Browser extension for recording webpage UI micro-interactions *above* native display resolution, exporting **separate, independently keyframeable video and cursor layers** directly into Studio or `remotion.new`, with WebMCP agentic shot setup.
* **Prompt-to-Video Template (`--prompt-to-video`)**: Turn a text prompt into a short video with auto-generated script, images, and voiceover (OpenAI + ElevenLabs).
* **Community YouTube & Shorts Tooling** (`/docs/resources`):
  * `remotion-qa`: Automated render gate checking rendered videos for sound-off readability, dead air, mobile type sizes, and **Shorts/Reels UI safe-zone overlap**.
  * `video-shotcraft`: Agent skill with 106 cinematic product shot recipes, 161 motion previews, and SFX.
  * `BrewReel` & `Aeon`: Autonomous agent skills turning briefs/storyboards into vertical 1080×1920 videos.
  * `YouTube transcript quote cards` example, `Podcast Maker`, `Quote Shorts`, `Comment-to-DM box`.

---

## 5. Starter Templates, Element Libraries & Free Companion Tools

### 5.1 Official Templates (`npx create-video@latest`)
* **Free Templates (20)**: `Blank`, `Hello World`, `TikTok` (local Whisper.cpp word-by-word captions), `Audiogram` (podcast clips), `Music Visualization`, `Code Hike`, `Overlay` (NLE transparent graphics), `Still` (thumbnails/images), `Recorder` (webcam+screen), `3D` (React Three Fiber), `Skia`, `Prompt to Video`, `Prompt to Motion Graphics SaaS Starter Kit`, `Element Library`, `Render Server (Express.js)`, `Next.js`, `Next.js (Vercel Sandbox)`, `React Router 7`, `Electron`, `Stargazer`.
* **Paid Templates (3, one-time purchase for Free License holders)**:
  * **Editor Starter**: Full customizable web non-linear video editor template (80+ feature flags, undo/redo, snapping, cropping, captions, Lambda & client-side rendering).
  * **Watercolor Map**: Stylized animated map template.
  * **`<Timeline />`**: Paid multi-track drag-and-drop timeline component for Remotion Player apps.

### 5.2 Element Libraries & Component Kits (`/elements/libraries` & `/docs/resources`)
* **Studio-Integrated Element Libraries** (copies editable source code + assets directly into your repo): **Remotion Elements**, **Remocn**, **Lexington Themes**, **snapcn** (software-style UI video components), **Banger Elements**. You can also publish your own private/public library.
* **Open-Source Community Kits**: **Onda** (70 components + 18 transitions), **RemotionUI**, **Remotion Bits**, **SwiftClip** (30 templates), **RenderComp Free** (50 MIT templates), **cliphou.se** (MIT-0 editable templates).

### 5.3 Free Companion Utilities
* **`remotion.new`**: Hosted zero-install Remotion Studio in the browser.
* **`remotion.dev/convert`**: Free, offline, ad-free browser video converter powered by WebCodecs/Mediabunny (also burns Canvas Capture cursors into video).
* **`remotion.media`**: Free CDN test media files & sound effects.

---

## 6. Rendering, Codecs & Scaling Options

### 6.1 Output Codecs & Formats (`/docs/encoding`)
| Codec | Extensions | Best Use Case | Hardware Acceleration |
| :--- | :--- | :--- | :--- |
| **H.264** *(default)* | `.mp4`, `.mov`, `.mkv` | Standard YouTube & Shorts uploads (fast, universal) | macOS, Linux, **Windows (NVIDIA GPU)** |
| **H.265 / HEVC** | `.mp4`, `.mkv`, `.hevc` | Smaller high-res files | macOS, Linux, **Windows (NVIDIA GPU)** |
| **ProRes** | `.mov`, `.mkv`, `.mxf` | High-bitrate NLE intermediates & transparent overlays | macOS |
| **VP8 / VP9** | `.webm`, `.mkv` | Transparent web/OBS overlays (`yuva420p` + `png` frames) | CPU |
| **AV1** | `.mp4`, `.webm`, `.mkv` | Ultra-small file sizes (slower encode; not on Lambda/Linux ARM64) | CPU |
| **Other Outputs** | `.gif`, `.png`, `.jpeg`, `.webp`, `.pdf`, `--sequence`, `.mp3`, `.aac`, `.wav` | Thumbnails, image sequences, GIFs, audio-only masters | — |

### 6.2 Where You Can Render (`/docs/compare-ssr`)
| Method | Best For | Key Highlights |
| :--- | :--- | :--- |
| **Local Studio / CLI** | Solo YouTubers & small teams | Zero cloud cost; supports Windows NVIDIA GPU H.264/H.265 hardware encoding, parallel encoding, and benchmarking (`npx remotion benchmark`). |
| **Client-Side (`@remotion/web-renderer`)** | Browser tools & static Studio deployments | Stable (v4.0.491+); uses WebCodecs + Mediabunny with zero server cost. *Caveats: Chrome 94+/Firefox 130+/Safari 26+, subset of HTML/CSS, no transparent ProRes yet.* |
| **AWS Lambda (`@remotion/lambda`)** | Fast cloud renders & mass automation | Recommended cloud option. Distributed up to **200× concurrency** (80s video in ~15s; 2hr video in ~12min; from ~\$0.01/min AWS compute). Supports webhooks, Python/Go/PHP/Ruby SDKs. CPU-only. |
| **Vercel Sandbox (`@remotion/vercel`)** | Simplest cloud deployment | Push-to-deploy ephemeral Linux VM + Vercel Blob; supports detached long renders. No distributed rendering, CPU-only. |
| **Node.js / Bun Server / Docker / GitHub Actions** | High-volume self-hosted or CI pipelines | Cheapest per-render at scale; supports cloud GPUs (e.g., AWS EC2 `g4dn.xlarge` guide). |
| **GCP Cloud Run / Cloudflare Containers** | Alternative clouds | Cloud Run is **Alpha** (minimal active dev, no `<Artifact>` support); Cloudflare Containers is a PoC demo. |

---

## 7. Licensing, Requirements & Important Caveats

### 7.1 Licensing Breakdown (`/pricing` & `/docs/license/faq`)
* **Free License (\$0)**: Individuals (personal or commercial), teams/companies with **≤ 3 total people** (even if incorporated), non-profits, and evaluators. Includes **100% of framework features** and unlimited local or cloud automation.
* **Company License (required for for-profit companies with 4+ total headcount)**:
  * **Remotion for Creators**: **\$25/mo per seat** — manual video creation, Studio editing, AI agents, and local motion design systems.
  * **Remotion for Automators**: **\$0.01 per render (\$100/mo minimum)** — programmatic rendering APIs/CLI automations, SaaS apps, embedded `<Player>` products. Automation developers do not need a Creators seat.
* **Enterprise License (starting at \$500/mo)**: Includes Editor Starter, private Slack/Discord/Teams support, monthly consulting, compliance forms, and custom terms.

### 7.2 System Requirements & Platform Notes
* **Runtime**: Node.js 16+ or Bun 1.0.3+ (Windows, macOS 15 Sequoia+, Linux with glibc 2.35+; Alpine Linux and NixOS are unsupported).
* **Deprecated Packages**: `@remotion/media-parser` and `@remotion/webcodecs` were deprecated in Feb 2026 in favor of **Mediabunny** (sponsored and adopted by Remotion).
* **In Development / Experimental**: **Canvas Capture** (experimental extension) and **Remotion SDK** (waitlist—in-browser React video compiler for building agentic video creation inside custom apps).

---

## 8. Quick-Start Recommendations for a YouTube Channel

1. **Zero-Friction Test Drive**: Open `remotion.new` in your browser, or scaffold locally in your workspace with:
   ```bash
   npx create-video@latest --skills
   ```
2. **If You Edit in DaVinci Resolve / Premiere Pro**: Start with `--overlay` for reusable lower thirds/callouts/subscribe banners, and use **OpenTimelineIO (`.otio`)** + **WebGPU Video Matting** for complex motion-graphics segments you drop right into your NLE.
3. **If You Make Coding / Tech / Explainer Videos**: Combine `--code-hike`, `@remotion/rough-notation`, `@remotion/mac-cursors`, `@remotion/sfx`, and `/remotion-maps` with **Agent Skills** so you can prompt scenes and refine timing/keyframes visually in Studio.
4. **If You Produce Shorts, Podcasts or High-Volume Series**: Start with `--tiktok` (auto-captions via Whisper) or `--audiogram`, add a `<Still>` composition for matching thumbnails, and emit YouTube chapters + `.srt` files automatically with `<Artifact>`.
