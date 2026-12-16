# Master Longform YouTube QC Benchmark Framework (v2.0)

**Owner:** Nadia Okafor — Longform YouTube QC Expert  
**Scope:** Universal, format-agnostic Quality Control (QC) benchmark standard for **all production-grade Longform YouTube videos** (typically 8–120+ minutes across live-action, documentary, educational, motion-graphics/programmatic, screen-capture, podcast, entertainment, and AI-assisted hybrid productions).  
**Audience:** Video editors, producers, channel leads, and **consulting AI agents** requesting pre-publication QC audits, production standards, or remediation plans for specific YouTube projects.  
**Machine-Readable Companion:** [qc_rubric_schema.json](file:///E:/PROJECTS/GITHUB/az4mary/YouTube/Odd_Wiring/PERFORMANCE%20REVIEW/Expert_Contracts/qc_rubric_schema.json)

---

## 1. Mission, Philosophy & Multi-Agent Consultation Protocol

### Core QC Philosophy
1. **Zero-Vibes Verification:** Every QC judgment must map to a measurable engineering threshold, a platform rule, a documented retention principle, or a timestamped visual/audio defect.
2. **Hard Gates Over Averages:** A 98/100 visual grade does not override a single P0 blocker (e.g., audio clipping, unlicensed music, leaked API key, broken lip-sync, or undisclosed realistic AI synthesis).
3. **Genre-Intelligent Standards:** A 45-minute investigative documentary, a 14-minute coding tutorial, a 90-minute multi-cam podcast, and a 12-minute high-retention challenge video have **different optimal pacing, loudness ranges, and visual cadences**—never enforce one genre's template blindly onto another.
4. **Multi-Device Reality:** Every long-form YouTube video must hold up simultaneously on **6-inch mobile displays (phone speakers)**, **desktop browsers**, and **65-inch 4K Living Room Connected TVs (CTV)** where compression, overscan, and softness are mercilessly exposed.

### Multi-Agent Consultation Intake Contract
When another AI agent consults Nadia Okafor for a QC pass or pre-production benchmark check, it should provide (or Nadia will request/infer):

| Intake Field | Purpose |
| :--- | :--- |
| **1. Archetype / Genre** | One of the 8 archetypes in Section 3 (selects pillar weights, pacing cadence, and LRA targets) |
| **2. Target Delivery Spec** | Resolution (`4K`/`1440p`/`1080p`), FPS, SDR vs. HDR, Stereo vs. 5.1, MLA dubbing planned? |
| **3. Packaging Package** | Planned Title(s), Thumbnail(s) (including up to 3 *Test & Compare* A/B variants), target audience |
| **4. Monetization & Policy Context** | Monetized (`≥ 8 min` mid-rolls?), Sponsored/Affiliate (FTC?), Uses AI voice/video/upscaling?, Brand-safety tier |
| **5. Asset Under Review** | Video file, timeline/script, SRT/VTT captions, audio stems, or automated `ffprobe`/`ffmpeg` logs |

**Standard Consultation Output:** Every review returns (a) **Release Verdict** (`PASS` / `CONDITIONAL PASS` / `FAIL`), (b) **P0 Auto-Fail Gate Matrix**, (c) **Genre-Weighted 100-Point Scorecard**, (d) **Time-Coded Defect Log** (`TC | Severity | Pillar | Measurable Defect | Exact Remediation`), and (e) **Pre-Publish Studio Checklist**.

---

## 2. Release Decision Gates, Severity Taxonomy & 8-Pillar Rubric

### Release Status Thresholds

| Verdict | Criteria | Required Action |
| :--- | :--- | :--- |
| **PASS (Production-Grade)** | **0 P0 Blockers**, **0 unresolved P1s**, Total Score **≥ 90 / 100**, and **no pillar below 75%** | Cleared for YouTube upload, metadata packaging & unlisted CDN verification |
| **CONDITIONAL PASS** | **0 P0 Blockers**, Total Score **80–89 / 100**, max **3 isolated P1s** (fixable without structural re-edit) | Patch listed timecodes; run targeted delta-QC on patched ranges + re-verify export hash/loudness |
| **FAIL (Rework Required)** | **≥ 1 P0 Blocker**, OR Total Score **< 80 / 100**, OR **any pillar < 65%** | Return to edit/mix/motion/legal; execute full re-QC pass after revision |

### Defect Severity Taxonomy
- **P0 — Blocker (Auto-Fail):** Platform-penalizing, viewer-breaking, safety-hazardous, or legally exposing defect. Publication is strictly blocked until resolved.
- **P1 — Major (Must Fix Before Release):** Noticeable craft, audio, readability, pacing, or platform-UI defect that degrades perceived authority, retention, or ad performance.
- **P2 — Minor (Polish / Backlog):** Subtle imperfection unlikely to trigger drop-off or complaints (logged for polish if budget/time allows, or rolled into next-episode production standards).

### Twelve Hard Auto-Fail Gates (P0 Preflight)

Any single **FAIL** triggers an immediate **QC FAIL**, regardless of total score:

| Gate ID | Gate Name | Fail Condition |
| :--- | :--- | :--- |
| `P0-01` | **Stream & Frame Integrity** | Dropped/frozen frames (`> 0.5s` unintended), black/flash frames, offline-media slates, render corruption, or interlacing combing |
| `P0-02` | **A/V Synchronization** | Audible/visible lip-sync or hit-point drift exceeding `±2 frames` (`> +45 ms` audio early or `< -45 ms` audio late in strict QC; hard ceiling `-125 ms`) |
| `P0-03` | **Audio Clipping & Phase Collapse** | Sustained digital clipping, True Peak `> -0.3 dBTP`, severe hum/buzz/distortion, or mono-sum phase cancellation (`correlation < 0` on dialogue) |
| `P0-04` | **Voice Intelligibility** | Primary speech unintelligible on phone speakers due to extreme reverb, mic failure, AI-TTS gibberish/hallucinations, or music overpowering voice |
| `P0-05` | **Broken Compositing / Keying** | Matte holes, severe background bleed-through, green/blue spill halos, harsh jagged roto tearing, or unintended aspect-ratio stretching |
| `P0-06` | **Photosensitive Epilepsy (PSE) Safety** | Violates `ITU-R BT.1702` / `WCAG 2.3.1` (`> 3` high-luminance or saturated-red flashes per second across `> 25%` screen area) |
| `P0-07` | **Factual, Spelling & Data Integrity** | Misspelled names/brands/titles, broken on-screen math, wrong units, or demonstrably false visual labels/claims |
| `P0-08` | **Copyright & Asset Rights** | Unlicensed/un-whitelisted music, watermarked stock clips, or uncleared third-party footage beyond defensible Fair Use |
| `P0-09` | **Synthetic / Altered Content Disclosure** | Realistic AI voice cloning, face-swapping, or fabricated real-world scenes missing YouTube's mandatory *Altered or Synthetic Content* disclosure plan |
| `P0-10` | **FTC Paid Promotion Compliance** | Sponsored/paid/material-connection segment lacking clear audible + visual disclosure and YouTube Studio *Contains paid promotion* flag |
| `P0-11` | **Privacy & Security Redaction** | Exposed PII (personal phone/address/email), passwords, API keys, OAuth tokens, private browser tabs, or unconsented sensitive bystander info |
| `P0-12` | **Severe Policy / Monetization Violation** | Hate speech, slurs, graphic harm, misleading medical/financial claims without disclaimers, or deceptive clickbait contradicting all packaging variants |

### Base 8-Pillar Weighted Rubric (100 Points)

*Default baseline weights below; see Section 3 for genre-specific weight profiles.*

| # | Pillar | Base Weight | Floor (75%) | Core Question Answered |
| :---: | :--- | :---: | :---: | :--- |
| **1** | Technical Delivery, Encoding & Color Pipeline | **10 pts** | 7.5 | Will YouTube ingest and transcode this cleanly on 4K TV, Desktop, and Mobile? |
| **2** | Audio Engineering, Loudness & Sound Design | **20 pts** | 15.0 | Does it sound effortless, balanced, intelligible, and fatigue-free for 10–60+ min? |
| **3** | Visual Craft, Camera, Lighting & Compositing | **15 pts** | 11.25 | Are exposure, focus, color, framing, keying, and source assets cohesive and sharp? |
| **4** | Motion Design, Typography & Info Design | **10 pts** | 7.5 | Do graphics clarify ideas, animate smoothly, and read clearly on a 6-inch phone? |
| **5** | Long-Form Structure, Pacing & Retention | **20 pts** | 15.0 | Does the hook validate packaging, sustain momentum, and avoid retention cliffs? |
| **6** | Editorial Accuracy, Continuity & Brand Fidelity | **10 pts** | 7.5 | Are facts, spelling, math, jump-cut continuity, and brand identity airtight? |
| **7** | YouTube Platform, Safe Zones & Accessibility | **10 pts** | 7.5 | Are CTV/mobile/CC/End-Screen zones, captions, and chapters engineered for YouTube? |
| **8** | Policy, Monetization, Mid-Rolls & Compliance Hygiene | **5 pts** | 3.75 | Are mid-roll pauses, disclosures, rights logs, and localization stems publish-ready? |
| | **TOTAL** | **100 pts** | **90+ Pass** | |

---

## 3. Genre-Specific Benchmark Profiles (8 Longform YouTube Archetypes)

Other AI agents should classify their project into one of these 8 archetypes before scoring. Each archetype adjusts pillar weights (always summing to 100) and sets realistic operational targets.

### Archetype Weight Override Matrix

| Archetype | P1 Tech | P2 Audio | P3 Visual | P4 Motion | P5 Pacing | P6 Editorial | P7 Platform | P8 Policy |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Base Default** | 10 | 20 | 15 | 10 | 20 | 10 | 10 | 5 |
| **1. Talking-Head Authority / Educational / B2B** | 10 | 20 | 15 | 12 | 18 | 10 | 10 | 5 |
| **2. Documentary / Investigative / Video Essay** | 10 | 20 | 15 | 10 | 20 | 12 | 8 | 5 |
| **3. Motion-Graphics / Animation / Programmatic / Faceless** | 10 | 20 | 8 | 22 | 18 | 9 | 8 | 5 |
| **4. Screen-Capture / Technical & Coding Tutorial** | 10 | 18 | 15 | 12 | 15 | 12 | 10 | 8 |
| **5. Video Podcast / Multi-Cam Interview / Roundtable** | 10 | 25 | 15 | 5 | 20 | 10 | 10 | 5 |
| **6. Vlog / Travel / Cinema & Gear Review** | 12 | 18 | 20 | 7 | 20 | 8 | 10 | 5 |
| **7. High-Retention Entertainment / Challenge / Gaming** | 10 | 18 | 12 | 10 | 27 | 8 | 10 | 5 |
| **8. Hybrid Live-Action + Archival / AI-Assisted** | 10 | 20 | 14 | 12 | 18 | 11 | 8 | 7 |

### Archetype-Specific Operational Benchmarks & Primary Failure Traps

#### 1. Talking-Head Authority / Educational / B2B Explainer
- **Typical Length:** 8–25 min | **30s Hook Target:** 65–75%+ | **APV Target:** 40–55% (8–15m), 30–45% (15–25m)
- **Visual Beat Cadence:** State change every **8–18s** (A-roll ↔ punch-in `108–115%` ↔ diagram/data-viz ↔ B-roll ↔ PiP).
- **Audio LRA Target:** **4–7 LU** (tight, crisp spoken intelligibility; quiet/dry analytical pockets without nonstop music fatigue).
- **Top QC Traps:** Soft webcam footage juxtaposed with sharp 1080p/4K vectors; eyeglass glare; untreated room reverb; "information dump" charts disappearing before viewers can read numbers; burying value under a 45-second personal bio.

#### 2. Documentary / Investigative / Video Essay
- **Typical Length:** 15–60+ min | **30s Hook Target:** 70–80%+ | **APV Target:** 35–55%
- **Visual Beat Cadence:** Narrative-driven (**5–15s** average shot length, with deliberate slow holds for emotional weight; act resets every **4–8 min**).
- **Audio LRA Target:** **6–11 LU** (controlled cinematic dynamics; whisper-to-climax swings still audible on mobile without clipping).
- **Top QC Traps:** Archival clips inconsistently scaled/pillarboxed; unverified dates/quotes/citations; music stems clashing across act transitions; missing Fair Use transformation or source attributions; abrupt mid-sentence mid-roll breaks breaking narrative tension.

#### 3. Motion-Graphics / 2D–3D Animation / Programmatic / Faceless (After Effects, Remotion, Blender)
- **Typical Length:** 8–25 min | **30s Hook Target:** 70–80%+ | **APV Target:** 40–60%
- **Visual Beat Cadence:** Continuous visual progression (**3–8s** per kinetic beat), morphing diagrams rather than hard-cut PowerPoint resets.
- **Audio LRA Target:** **4–7 LU** (voiceover + layered tactile SFX are the entire anchor of presence).
- **Top QC Traps:** Subpixel text jitter or linear robotic easing; font fallback/missing glyphs in programmatic renders (e.g., Remotion/headless Chrome); alpha-premultiplication dark fringes; gradient banding on dark backgrounds (upload 1440p/4K + subtle 1–2% film grain/dither!); monotonous AI TTS prosody drift; crossing into YouTube's **"Inauthentic / Mass-Produced AI Content"** policy if lacking original script/visual storytelling.

#### 4. Screen-Capture / Technical Walkthrough / Software & Coding Tutorial
- **Typical Length:** 10–45+ min | **30s Hook Target:** 65–75%+ | **APV Target:** 35–50% (utility-driven; chapter scrubbing is normal)
- **Visual Beat Cadence:** Dynamic zooms (`150–250%`) onto active code/UI panels every **10–25s**; clear cursor highlighting; clean step-completion checkpoints.
- **Audio LRA Target:** **4–6 LU** (keyboard clatter/mouse clicks gated or de-clicked; consistent gain across multi-session screen captures).
- **Top QC Traps:** **P0 Security leaks** (`.env` files, API keys, AWS/Stripe tokens, personal email notifications, browser bookmarks); unreadable `10px` IDE font on mobile; Variable Frame Rate (VFR) screen-capture lip-sync drift over 30+ minutes; 60Hz UI scrolling recorded at 24fps causing judder; skipped setup steps breaking viewer reproducibility.

#### 5. Video Podcast / Multi-Cam Interview / Roundtable
- **Typical Length:** 30–120+ min | **30s Hook Target:** 75–85%+ (via cold-open teaser!) | **APV Target:** 25–45%
- **Visual Beat Cadence:** Active speaker cut within **0.5–1.5s** of turn-taking, reaction cutaways every **15–35s**, wide-shot resets on topic shifts.
- **Audio LRA Target:** **4–6 LU** (strict host-to-guest loudness matching within `±1.5 LU`; automix/ducker gating inactive mics so cross-bleed reverb doesn't muddy speech!).
- **Top QC Traps:** Starting with 2 minutes of dead banter/audio-check instead of a 15–30s high-stakes cold open; camera color/exposure mismatch between Cam A, Cam B, and Wide; guest mic 8 dB quieter than host; remote guest Zoom/Riverside packet-loss or sync drift after minute 25.

#### 6. Vlog / Travel / Lifestyle / Cinema & Gear Review
- **Typical Length:** 10–30 min | **30s Hook Target:** 68–78%+ | **APV Target:** 40–55%
- **Visual Beat Cadence:** Varied shot sizes (Wide/Medium/Tight/Macro), natural sound bridges (J-cuts and L-cuts), clean B-roll sequencing.
- **Audio LRA Target:** **5–9 LU** (wind/handling noise controlled; ambient nat-sound preserved cleanly under narration).
- **Top QC Traps:** Mismatched shutter angle (choppy daylight motion without ND filter); mixed camera log profiles graded inconsistently (e.g., Sony S-Log3 + DJI D-Log M + iPhone); LED/fluorescent `50/60Hz` banding flicker; horizon tilt; warp-stabilizer jello; missing FTC disclosure on loaned/sponsored review units.

#### 7. High-Retention Entertainment / Challenge / Gaming Long-Form
- **Typical Length:** 10–35 min | **30s Hook Target:** 78–88%+ | **APV Target:** 50–70%
- **Visual Beat Cadence:** Rapid visual escalation (**2–6s** average cut in Act 1, settling to **4–10s** in Act 2), escalating stakes/twists every **90–120s**, zero dead air.
- **Audio LRA Target:** **5–8 LU** (high-energy SFX/shouts strictly brickwall-limited at `-1.0 dBTP` so laughter/screams don't blow out viewer ears!).
- **Top QC Traps:** **PSE flashing hazards** (`ITU-R BT.1702` violations from rapid strobe cuts/game flashes); exhausting over-compressed `-7 LUFS` master turned down harshly by YouTube; audio-level whiplash between whispers and screams; high-motion foliage/gameplay macroblocking (MUST upload 1440p/4K at high bitrate to force VP9/AV1!).

#### 8. Hybrid Live-Action + Archival / AI-Assisted Long-Form
- **Typical Length:** 10–40 min | **30s Hook Target:** 70–80%+ | **APV Target:** 38–55%
- **Visual Beat Cadence:** Seamless tonal cohesion across live-action A-roll, historical/stock B-roll, motion graphics, and AI-generated visuals.
- **Audio LRA Target:** **5–8 LU** (consistent acoustic space when blending human speech with AI voice segments or archival clips).
- **Top QC Traps:** **P0 Altered/Synthetic Content disclosure omission** for realistic AI visuals/voice clones; visual "uncanny seam" (AI morphing hands/gibberish background text/anachronistic clothing/extra limbs); inconsistent grain/color palette between synthetic B-roll and camera footage.

---

## 4. Pillar 1 — Technical Delivery, Encoding & Color Pipeline (10 pts)

### Official YouTube Ingest & Mastering Specifications (SDR & HDR)

| Parameter | Production-Grade Master (PASS) | Warning / Fail Threshold |
| :--- | :--- | :--- |
| **Container** | `.MP4` (or `.MOV` for ProRes/DNxHR mezzanine upload); **`moov` atom at front** (`-movflags +faststart`), no edit lists | Broken index, non-faststart huge MP4s, obscure containers |
| **Resolution Strategy** | **4K UHD (`3840×2160`)** or **1440p (`2560×1440`)** preferred — triggers YouTube's **VP9 / AV1** higher-efficiency encoding tier even for 1080p viewers. Native `1920×1080` acceptable only for low-motion/clean graphics when bitrate is high. | `< 1080p`, non-16:9 stretched video, or baked-in black letterbox/pillarbox bars on a 16:9 canvas |
| **Frame Rate** | **Constant Frame Rate (CFR):** `23.976`, `24`, `25`, `29.97`, `30`, `50`, `59.94`, or `60 fps` matching native capture/timeline | Variable Frame Rate (VFR), mismatched pulldown judder (24↔30 choppy cadence) |
| **Scan Type** | **Progressive (`p`)** only (`idet` confirms progressive) | Interlaced fields (`1080i` combing artifacts) |
| **SDR Video Codec & Encoding** | **ProRes 422 / DNxHR SQ+** (ideal mezzanine) OR **H.264 High Profile / H.265 Main** (`4:2:0`, 8-bit or 10-bit), **Closed GOP = ½ frame rate** (e.g., `15` for 30fps, `30` for 60fps), `2` consecutive B-frames, CABAC, VBR 2-pass | Low-profile baseline H.264, open GOP errors, excessive bitrate starvation |
| **SDR Video Bitrate (H.264/H.265)** | **1080p30:** `15–25 Mbps` (official floor `8 Mbps`) · **1080p60:** `24–35 Mbps` · **1440p30:** `24–35 Mbps` · **4K30:** `50–80 Mbps` (official `35–45`) · **4K60:** `75–100+ Mbps` (official `53–68`) | `< 8 Mbps` at 1080p or `< 30 Mbps` at 4K (causes dark-gradient banding & foliage macroblocking) |
| **HDR Delivery (If HDR)** | **10-bit HEVC (H.265) or ProRes 422 HQ**, **Rec.2020** primaries, **PQ (ST 2084)** or **HLG** transfer, valid **MaxCLL / MaxFALL** metadata; bitrate `+20–30%` over SDR; verify YouTube's automatic SDR tone-map looks clean | Unflagged HDR looking washed/gray on SDR displays, or blown-out specular highlights in SDR trim |
| **SDR Color Pipeline & NCLC** | **Rec.709**, explicit NCLC tags **`1-1-1`** (Primaries: BT.709, Transfer: BT.709, Matrix: BT.709), square pixels (`1:1`), legal video range (`16–235` 8-bit / `64–940` 10-bit) verified | macOS/QuickTime **gamma shift (`1-2-1` mismatch)** causing milky/washed blacks, Rec.601 color matrix shift, or crushed/clipped full-vs-limited range errors |
| **Gradient Banding Prevention** | Smooth dark/teal/sky gradients verified at 100% zoom; 10-bit export or subtle `0.5–1.5%` fine dither/grain applied to flat synthetic backgrounds | Visible contour banding rings on dark motion-graphic gradients |
| **Audio Stream Spec** | **AAC-LC `320–384 kbps`** (min `256 kbps`) or uncompressed **24-bit PCM** (in ProRes/MOV), **`48 kHz`**, Stereo (`2.0`) or `5.1` | `< 192 kbps` AAC, `44.1 kHz` sample-rate mismatch, or dual-mono panned left/right only |

---

## 5. Pillar 2 — Audio Engineering, Loudness & Sound Design (20 pts)

> [!IMPORTANT]
> On long-form YouTube, **viewers abandon bad audio within 15–30 seconds**, whereas they frequently forgive average camera gear. Audio is tied with Pacing as the single highest-weighted pillar (20–25%).

### Core Loudness & Dynamics Benchmarks

| Metric | Production-Grade Benchmark (PASS) | Warning / Fail Threshold |
| :--- | :--- | :--- |
| **Integrated Loudness** | **`-14.0 LUFS` (`±1.0 LU`, i.e. `-15.0` to `-13.0 LUFS`)** measured per ITU-R BS.1770-4 / EBU R128 | `< -17 LUFS` (YouTube **turns down only** and does **not** boost quiet videos — plays noticeably weaker than adjacent videos!) or `> -11 LUFS` (YouTube turns down aggressively, leaving a fatigued/crushed mix) |
| **True Peak Ceiling** | **`≤ -1.0 dBTP`** (preferred **`-1.5 dBTP`**) | `> -0.3 dBTP` (causes inter-sample clipping when YouTube transcodes to **Opus** / **AAC**) |
| **Loudness Range (LRA)** | Spoken-word/Tutorial/Podcast: **`4–7 LU`** · Documentary/Cinema: **`6–11 LU`** | `> 12 LU` (viewer rides volume between whispers and shouts) or `< 3 LU` (fatiguing brickwall squash) |
| **Momentary / Short-Term Spikes** | Sudden SFX/laughter/shouts controlled cleanly; no section jumps `> +4 LU` over dialogue baseline without artistic intent | Jumpscare-level volume spikes on transitions, sponsor reads, or outro music |
| **Mono Compatibility & Phase** | Stereo correlation **`+0.5` to `+1.0`** on dialogue (`aphasemeter`); voice sounds full and identical when summed to mono (phone speaker test) | Phase correlation `< 0` causing hollow/tinny voice or total dialogue cancellation on mono phone speakers |
| **Noise Floor & Acoustic Hygiene** | Clean room tone / noise floor **`≤ -55 dBFS`** (ideal `≤ -60 dBFS`); high-pass filter `70–90 Hz`; de-essed (`5–8 kHz`); zero plosives, mouth clicks, hum (`50/60 Hz`), or abrupt silence drop-outs between edits | Audible boxy room reverb, conference-mic mud, pumping noise gates, or "underwater/swishy" over-processed AI denoise artifacts |
| **Dialogue-to-Music Separation** | Music sits **`-18` to `-24 dB`** below voice during active speech (dynamic ducking + subtle `-2 to -3 dB` mid-side EQ carve at `1–4 kHz`), swelling naturally in pauses/chapter resets | Music masking consonants, lyric vocals competing with narrator speech, or a single short track looped endlessly for 20 minutes |
| **SFX & Soundscape Architecture** | Purposeful, level-matched micro-SFX (`-14` to `-22 dB` relative to voice) supporting visual reveals, UI clicks, and scene transitions; deliberate **dry/quiet breathing pockets** across long runtimes | Zero sonic punctuation on dense motion-graphic builds, OR loud/repetitive stock-whoosh fatigue |
| **Lip-Sync & A/V Alignment** | Strict QC: **`±1 frame`** (`±17–42 ms`) verified at **head, middle, and tail** of final export | Detectable drift (`> +45 ms` early or `< -45 ms` late; broadcast hard limit `-125 ms`) |

### AI Voiceover (TTS) & Multi-Language Audio (MLA) QC
- **TTS / AI Voiceover Checks:** Scan full runtime for (a) **prosody/timbre drift** across chapters, (b) mispronounced acronyms, technical terms, or non-English proper nouns, (c) missing natural breath pauses between sentences, and (d) clipped final consonants or phantom audio glitches.
- **Multi-Language Audio (MLA) & Dubbing Readiness:** If the channel localizes or plans YouTube MLA tracks:
  - Maintain clean **DX (Dialogue)**, **MX (Music)**, and **FX (Effects)** stems so a **clean M&E (Music & Effects) mix** exists with **zero original-language dialogue bleed**.
  - Avoid gratuitous baked-in text walls that conflict with dubbed languages (archive a **textless master** or modular graphics project).
  - Verify translated tracks preserve matching LUFS (`-14 LUFS`), sync with visual beats, and pair with localized titles/descriptions/thumbnails.

---

## 6. Pillar 3 & Pillar 4 — Visual Craft, Compositing, Motion & Info Design (25 pts combined)

### Pillar 3: Visual Craft, Camera, Lighting, Compositing & Source Integrity (15 pts)

| Dimension | Production-Grade Benchmark (PASS) | Warning / Fail Threshold |
| :--- | :--- | :--- |
| **Focus & Source Resolution** | Tack-sharp focus on presenter eyes / primary subject; no soft upscaled 720p webcam footage placed alongside sharp 1080p/4K vector graphics | Missed autofocus pulsing ("focus breathing"), soft compressed source creating a jarring "uncanny quality gap" |
| **Exposure & Color Scopes** | Balanced exposure (`0–100 IRE` legal range, no unintended highlight clipping or crushed muddy blacks); natural skin tones aligned along the **vectorscope skin-tone line** across all skin complexions | Overexposed foreheads, green/magenta tint cast, inconsistent white balance across multi-cam angles or cuts |
| **Lighting & Glare Control** | Intentional key/fill contrast + subtle background separation; lights angled `30–45°` off-axis to eliminate screen/ring-light glare on eyeglasses | Flat overhead fluorescence, distracting bright monitor reflections obscuring eyes |
| **Optical & Sensor Artifacts** | Clean 180° shutter motion blur; zero `50/60 Hz` LED banding flicker, moiré shimmer on striped shirts, visible sensor dust spots, dead pixels, or stabilization warp jello | Flickering practical lights, distracting rolling-shutter wobble, visible warp edges |
| **Framing, Eye-Line & Continuity** | Consistent direct-to-lens gaze (centered teleprompter); eyes on upper-third line; clean headroom (`8–12%`); jump cuts masked cleanly via punch-ins (`105–115%` max without softness), B-roll, or angle cuts | Frequent off-camera reading glances, cramped/excessive PiP headroom, jarring jump-cut head-snaps |
| **Keying, Roto & PiP Compositing** | Crisp alpha edges with zero green spill, dark premultiplication fringes, or shoulder fade-offs; matched color temperature & black floor between subject and background; use framed PiP containers whenever source lighting differs from graphic canvas | Soft-feathered floating cutouts over dark backgrounds, visible box vignettes, or bright flares cutting across hair edges |
| **Archival & AI-Visual Cohesion** | Consistent aspect-ratio wrapper (uniform clean pillarbox/styled frame) for mixed archival footage; zero AI-upscale "melting textures" or generative AI anatomy/text hallucinations | Jarring unframed black jumps, garbled AI background text, warped hands/faces |
| **Screen-Capture Craft (Tutorials)** | Native crisp DPI scaling (`125–200%` IDE/UI zoom so code is legible on mobile); capture frame rate matches timeline CFR (`30` or `60 fps`); clean cursor tracking; zero desktop clutter or OS toast popups | Microscopic `10pt` UI text, VFR audio desync, choppy 24fps UI scrolling, visible OS notifications |

### Pillar 4: Motion Design, Typography & Information Architecture (10 pts; 22 pts for Motion/Faceless)

| Dimension | Production-Grade Benchmark (PASS) | Warning / Fail Threshold |
| :--- | :--- | :--- |
| **Conceptual Value (Show, Don't List)** | Graphics actively explain mechanisms (progressive charts, timelines, diagrams, comparisons, callouts) synchronized within `±0.2s` of spoken cue | Decorative bullet-point slides parroting every word without adding clarity |
| **Mobile-First Legibility** | Max 2 font families; clear 3-tier hierarchy (Eyebrow / Headline / Supporting Label); minimum body/data label size **`≥ 36–42 px` at 1080p** (`≥ 72–84 px` at 4K); WCAG contrast **`≥ 4.5:1`** (`≥ 3:1` for large bold display) | Unreadable thin/small chart footnotes on 6-inch phones, low-contrast text over busy B-roll without gradient scrim/backdrop |
| **Animation & Spatial Continuity** | Smooth custom easing curves (ease-out/quintic); clean masked transitions with zero colliding text frames; spatial continuity (morphing an existing diagram into the next insight rather than hard-resetting every 4s) | Linear robotic movement, overlapping cross-dissolved text frames, subpixel text jitter, missing font fallbacks |
| **State & Formatting Precision** | Exact spelling, capitalization, alignment, and unit formatting preserved across inactive → active → exit states | Casing/spelling jumps between animation states (e.g., `Mcdermott` → `McDermott`), misaligned baselines |
| **Visual Freshness per Concept** | Each distinct spoken point receives a distinct visual beat or meaningful graphic evolution | Reusing an identical static graphic unchanged across multiple separate topics |

---

## 7. Pillar 5 — Long-Form Structure, Pacing & Retention Engineering (20 pts)

### Retention Curve Benchmarks (QC Calibration Targets)

| Runtime Tier | Poor (Rework Signal) | Average Baseline | Production-Grade Target |
| :--- | :---: | :---: | :---: |
| **0:00–0:30 Hook (All Long-Form)** | `< 50%` at 0:30 | `50% – 65%` | **`70% – 85%+`** (format-adjusted) |
| **Short Long-Form (`8–12 min`)** | `< 35%` APV | `35% – 45%` APV | **`50% – 65%+`** APV |
| **Core Long-Form (`12–25 min`)** | `< 30%` APV | `30% – 40%` APV | **`45% – 60%+`** APV |
| **Deep Dive / Extended (`25–60+ min`)** | `< 20%` APV | `20% – 30%` APV | **`35% – 50%+`** APV |

### Structural & Narrative QC Checkpoints
1. **0:00–0:15 Click-Promise Validation (Packaging Congruence):**
   - Does the opening 5–15 seconds immediately confirm the exact curiosity gap, stakes, or outcome promised by the **Title AND Thumbnail**?
   - **YouTube *Test & Compare* Rule:** If the channel is A/B testing up to 3 Title/Thumbnail variants, QC must verify that the first 30 seconds validates **every active variant** (since YouTube selects winners by **watch-time share**, not raw CTR — an incongruent high-CTR thumbnail loses tests and hurts distribution).
   - **Zero Dead Intros:** Eliminate generic channel greetings ("Hey guys, welcome back..."), slow 10-second animated logo stings, and un-earned biography dumps before delivering stakes.
2. **Macro Architecture & Open Loops:**
   - Clear **3–7+ narrative chapters** (`2–6 min` each depending on runtime) with distinct visual resets and clean emotional/intellectual progression.
   - Use **micro open loops** across chapter boundaries so resolving one point immediately raises the next question (preventing "satisfaction drop-off" exits).
3. **Micro-Pacing & Cognitive Load:**
   - Calibrate visual pattern interrupts to the archetype (Section 3) while trimming dead air, verbal fillers, and redundant restatements.
   - **Breathing Beats:** Complex charts, code blocks, or numerical breakdowns MUST hold long enough (`2–4s` after reveal) for a first-time viewer to parse them without pausing.
   - **Sponsor Read Integration:** Keep mid-video sponsor segments concise (`45–75s` max), tonally consistent, and placed *after* establishing momentum (never before minute 1:30–2:00 unless structurally native).
4. **Ending Momentum (Eliminating the "Wrap-Up Cliff"):**
   - **NEVER use premature verbal sign-off cues** ("In conclusion...", "So to wrap everything up...", "Thank you very much for watching...") 45–90 seconds before the end — these trigger an instant 40–60% retention plunge before End Screens appear.
   - Transition straight from the final insight into a **10–15 second contextual bridge** pitching one specific next video (`"If you want to see how X actually works in practice, click the video on screen right now..."`), keeping energy active straight through the End-Screen window.

---

## 8. Pillar 6 & Pillar 7 — Editorial Fidelity, Multi-Device Safe Zones & Accessibility (20 pts combined)

### Pillar 6: Editorial Accuracy, Continuity & Brand Fidelity (10 pts)
- **Zero-Error Copy Audit:** Verify 100% of lower-thirds, title cards, proper nouns, industry acronyms, dates, citations, numerical sums (e.g., percentage breakdowns summing to `100%`), currency/metric units, URLs, emails, and phone numbers.
- **Brand System Discipline:** Approved logo lockups, clearspace, typography, and color hex codes. Suppress persistent corner logo bugs during full-logo hero moments and end cards (never show double logos simultaneously).
- **Hypothetical / Illustrative Labeling:** Clearly label simulated charts, mockups, or illustrative estimates (`"Illustrative Example"` / `"Estimated"`) so viewers never confuse demos with audited client figures.
- **Narrative & Visual Continuity:** Confirm wardrobe, prop positions, numbering sequences ("Point 3 of 5" actually matches the 3rd point!), and promised payoffs ("I'll show you X later" is actually delivered).

### Pillar 7: YouTube Platform Safe Zones, CTV/Mobile Readiness & Accessibility (10 pts)

#### Multi-Device Safe-Zone Geometry (`1920×1080` / `3840×2160`)

| UI / Display Constraint | 1080p Pixel Clearance | 4K Pixel Clearance | % of Frame | QC Rule |
| :--- | :---: | :---: | :---: | :--- |
| **CTV / Smart TV Overscan Margin** | `≥ 96–100 px` all sides | `≥ 192–200 px` all sides | `~5%` perimeter | Keep ALL text, logos, and critical faces inside the inner 90% title-safe box |
| **Mobile & Closed Caption (CC) Bottom Zone** | Bottom `200–250 px` | Bottom `400–500 px` | Bottom `18–23%` | Keep essential lower-thirds, captions, and chart labels clear of centered bottom CC band & scrub bar |
| **Bottom-Right Watermark / Duration Badge** | `380 × 150 px` corner | `760 × 300 px` corner | `20% W × 14% H` | Keep critical data/branding out of bottom-right corner |
| **Top Mobile / Player Overlay Bar** | Top `110–130 px` | Top `220–260 px` | Top `10–12%` | Avoid vital text flush against top edge (obscured by mobile title & info card `i` button) |
| **YouTube End-Screen Window** | Final **`15–20 sec`** (hard min `5s`) | Final **`15–20 sec`** | Dedicated layout | Design clean background zones for **1–2 video/playlist cards** (`~615×345` to `640×360 px` at 1080p) + **Subscribe circle** (`~200–250 px` diam) with zero text/face collision; avoid cluttering all 4 max slots |

#### Accessibility & Viewer Safety Benchmarks
- **Photosensitive Epilepsy (PSE) Compliance (`P0-06`):** Adhere strictly to **`ITU-R BT.1702`** and **`WCAG 2.3.1`** — no more than **3 general or saturated-red flashes per second** exceeding luminance/area thresholds, and no high-contrast rapid alternating geometric stripes.
- **Captions & Subtitles (`.srt` / `.vtt`):**
  - Deliver a **human-verified sidecar caption file** (never rely on raw YouTube auto-captions for technical jargon, accents, acronyms, or names).
  - Readability standards: **`15–17 CPS`** (max `20 CPS` for fast dialogue), **max 2 lines** per cue, **`32–42 characters`** per line, clean semantic line breaks, speaker identification when off-screen or multi-speaker, and SDH cues (`[Music swells]`, `[Keyboard clicking]`) where narratively relevant.
- **Color-Blind Safe Visuals:** Charts, status badges, and diagrams must use **shape, hatching/pattern, or text labels in addition to color** (never rely purely on red vs. green differentiation).
- **Chapter & Metadata Alignment:** Video description timestamps (`00:00` mandatory start, `≥ 3` chapters, each `≥ 10s`) must match on-screen chapter titles and exact cut frames.

---

## 9. Pillar 8 — Policy, Monetization, Mid-Rolls & Compliance Hygiene (5 pts + P0 Gates)

### 2025–2026 YouTube Policy & Monetization Standards

1. **Mid-Roll Ad Break Optimization (May 2025+ Natural Breakpoint Standard):**
   - Eligibility: Long-form videos **`≥ 8 minutes`**.
   - **Natural Breakpoints Mandatory:** Since YouTube's May 2025 update, mid-roll slots placed mid-sentence or mid-action are flagged by YouTube Studio as **interruptive** and are **suppressed from serving ads**.
   - **Editorial QC Rule:** Engineer deliberate **`0.5–1.5 second` audio/visual breathing transitions** (chapter cards, topic closures, scene fades) roughly every **3–5 minutes** so manual or hybrid (manual + automatic) mid-roll slots land seamlessly without hurting retention or revenue.
   - Verify post-upload in YouTube Studio's **Mid-Roll Quality Feedback Tool** that zero manual slots carry the interruptive warning flag.
2. **Altered or Synthetic Content Disclosure (`P0-09`) & Inauthentic AI Policy:**
   - **Mandatory Disclosure:** Toggle YouTube Studio's *Altered or Synthetic Content* flag whenever realistic AI generates or alters a real person's voice/likeness, modifies real-world events/places, or depicts realistic scenes that never happened. (Be aware of Google **SynthID** and **C2PA** provenance signals.)
   - **Value-Add Check:** Ensure AI-assisted or faceless long-form videos contain original narrative writing, bespoke visual direction, and genuine viewer value so they never trigger YouTube's **Inauthentic / Mass-Produced Content** demonetization enforcement.
3. **Advertiser-Friendly Content Guidelines:**
   - *Updated Profanity Policy:* Casual/strong profanity early in the video (including the first 7 seconds) is now eligible for full monetization on YouTube, **HOWEVER** strong profanity in **titles or thumbnails**, slurs/hate speech, or profanity as the primary focus still triggers limited/no ads — and B2B/educational/family brand-safety tiers often require strict zero-profanity compliance per channel brief.
   - Verify sensitive topics (medical, legal, financial YMYL, tragedy/war coverage, dangerous stunts) include appropriate educational framing and clear disclaimers.
4. **FTC Paid Promotion & Affiliate Compliance (`P0-10`):**
   - If sponsored, gifted, or containing affiliate links: (a) clear **spoken disclosure** during endorsement, (b) legible **on-screen visual disclosure** (`"Paid Promotion"` / `"Includes Paid Sponsorship"`), (c) YouTube Studio **`Contains paid promotion`** checkbox enabled, (d) **above-the-fold** description disclosure (before `"Show More"`), and (e) explicit `[Affiliate Link]` labeling. Never use A/B thumbnail tests to disguise a sponsored video as an unbiased review.
5. **Copyright, Licensing & Privacy/Security Audit (`P0-08`, `P0-11`):**
   - Maintain a per-episode **License Manifest** (music track IDs + license/whitelisting certs, stock footage IDs, commercial font licenses).
   - Run a dedicated **Privacy & Secret-Scan Pass** on all B-roll and screen recordings: scrub emails, phone numbers, home addresses, license plates, passwords, `.env` secrets, API keys, browser bookmarks, and unconsented bystanders.

---

## 10. Studio 5-Pass QC Execution Protocol & Automated FFmpeg Tooling

Never QC a 10–60+ minute long-form video in a single distracted watch. Run five structured passes:

```mermaid
flowchart LR
    P1["Pass 1: Automated Preflight<br/>ffprobe + ffmpeg filters<br/>(Codec, CFR, LUFS, Peak, Black/Freeze)"] --> G1{"P0 Tech Pass?"}
    G1 -- No --> R1["REJECT TO EXPORT"]
    G1 -- Yes --> P2["Pass 2: Eyes-Closed Audio Pass<br/>Headphones + Phone Speaker Test<br/>(Reverb, Ducking, Phase, TTS, Sync)"]
    P2 --> P3["Pass 3: Muted Visual & Safe-Zone Pass<br/>1.5x Scrub + CTV/CC/End-Screen Grid<br/>(Typos, Keying, PSE, PII, Banding)"]
    P3 --> P4["Pass 4: 1.0x Cold Viewer & Policy Pass<br/>(Hook, Packaging, Pacing, Facts,<br/>Mid-Rolls, FTC, AI Disclosure)"]
    P4 --> G2{"Score >= 90 & 0 P0s?"}
    G2 -- No --> R2["TIME-CODED REVISION LOG"]
    G2 -- Yes --> P5["Pass 5: Unlisted YouTube CDN Check<br/>(Stats for Nerds, VP9/AV1, Captions,<br/>Chapters, Studio Mid-Roll Flags)"]
    P5 --> OK["QC PASS: CLEARED TO PUBLISH"]
```

### Automated Pass 1 Diagnostic Command Suite (`ffprobe` & `ffmpeg`)

Run these against the **final exported master file** (replace `NUL` with `-` on macOS/Linux):

#### 1. Container, Codec, Color Tags (`NCLC`), Faststart & Stream Audit
```bash
ffprobe -v error -show_format -show_streams -of json input.mp4
```
**Check for:** `codec_name`, `width`/`height`, `r_frame_rate` == `avg_frame_rate` (CFR), `bit_rate`, `color_primaries=bt709`, `color_trc=bt709`, `color_space=bt709` (`1-1-1` for SDR) or `bt2020nc` + `smpte2084`/`arib-std-b67` (HDR), `sample_rate=48000`, `channels=2`.

#### 2. Loudness (`-14 LUFS`), True Peak (`≤ -1.0 dBTP`) & LRA
```bash
ffmpeg -i input.mp4 -af "ebur128=peak=true" -f null NUL
```
**Pass targets:** Integrated `I` = `-14.0 ± 1.0 LUFS` · `True Peak` ≤ `-1.0 dBTP` · `LRA` within genre range (`4–7 LU` spoken / `6–11 LU` documentary).

#### 3. Audio Phase & Mono Compatibility Check
```bash
ffmpeg -i input.mp4 -af "aphasemeter=video=0,ametadata=print:key=lavfi.aphasemeter.phase" -f null NUL
```
**Pass target:** Dialogue sections consistently positive (`+0.5` to `+1.0`); flag any sustained negative phase (`< 0.0`).

#### 4. Variable Frame Rate (`vfrdet`) & Interlacing (`idet`) Check
```bash
ffmpeg -i input.mp4 -vf "vfrdet,idet" -an -f null NUL
```
**Pass target:** `VFR:0.000000` (strict CFR) and `Multi frame detection: Progressive` (zero TFF/BFF interlaced frames).

#### 5. Combined Single-Pass Anomaly Scanner (Black Frames, Frozen Video & Dead Silence)
```bash
ffmpeg -i input.mp4 \
  -filter_complex "[0:v]blackdetect=d=0.5:pix_th=0.10:pic_th=0.98[vb];[vb]freezedetect=n=0.003:d=2.0[vout];[0:a]silencedetect=noise=-50dB:d=2.0[aout]" \
  -map "[vout]" -f null NUL \
  -map "[aout]" -f null NUL
```
**Inspect every logged timestamp:** Confirm whether each black interval, freeze (`> 2.0s`), or silence (`> 2.0s` below `-50 dB`) is an intentional dramatic beat/chapter pause or an export/edit defect.

### Pass 5 — Post-Upload Unlisted YouTube Verification (Critical Final Step)
Always upload as **Unlisted** first and verify live on YouTube's CDN before flipping to Public/Scheduled:
1. **Right-click → *Stats for Nerds*:** Verify `Codecs` shows **`vp09`** or **`av01`** (not `avc1`), and `Content Loudness` is within **`±1.0 dB`** of `0 dB` (meaning YouTube did not squash your mix).
2. **YouTube Studio → *Checks*:** Confirm **Copyright** (zero Content ID claims) and **Ad Suitability** (green icon) pass.
3. **YouTube Studio → *Monetization / Mid-Rolls*:** Confirm zero manual mid-roll markers carry the *"Move ad slot to a natural breakpoint"* warning.
4. **Device Spot-Check:** Preview opening 60s, one complex graphic/code section, and final 25s End-Screen on **mobile phone (portrait + landscape, captions ON, speaker volume 40%)** and **desktop/TV** to verify zero CC/UI collisions.
5. **Metadata & Compliance Check:** Verify chapters render on scrub bar, `.srt` captions sync cleanly, *Contains paid promotion* / *Altered or synthetic content* checkboxes match disclosure requirements, and all *Test & Compare* thumbnails align with the opening 30s.

---

## 11. Universal QC Sign-Off Report Template (For Human & Agent Consultations)

```markdown
# Longform YouTube QC Report
- **QC Lead:** Nadia Okafor — Longform YouTube QC Expert
- **Consulting Agent / Producer:**
- **Project / Video Title:**
- **Archetype (1–8):**
- **Runtime / Resolution / FPS / Color:**
- **Measured Audio:** Integrated ___ LUFS | True Peak ___ dBTP | LRA ___ LU | Phase ___
- **Packaging Variants Audited:** Title(s) ___ | Thumbnail Count ___

## 1. Hard Auto-Fail Gate Matrix (P0)
| Gate | Status (PASS/FAIL/N/A) | Notes / Timecode |
| :--- | :---: | :--- |
| P0-01 Stream & Frame Integrity | | |
| P0-02 A/V Synchronization | | |
| P0-03 Audio Clipping & Phase | | |
| P0-04 Voice Intelligibility | | |
| P0-05 Compositing & Keying | | |
| P0-06 PSE Flash Safety (BT.1702) | | |
| P0-07 Factual, Spelling & Math | | |
| P0-08 Copyright & Asset Rights | | |
| P0-09 Synthetic Content Disclosure | | |
| P0-10 FTC Paid Promotion | | |
| P0-11 Privacy & Security Redaction | | |
| P0-12 Policy & Monetization | | |

## 2. Genre-Weighted Pillar Scorecard
| Pillar | Weight | Score | % | Status |
| :--- | :---: | :---: | :---: | :---: |
| 1. Technical Delivery & Color | | | | |
| 2. Audio & Sound Design | | | | |
| 3. Visual Craft & Compositing | | | | |
| 4. Motion & Info Design | | | | |
| 5. Long-Form Structure & Retention | | | | |
| 6. Editorial & Brand Fidelity | | | | |
| 7. YouTube Safe Zones & Accessibility | | | | |
| 8. Policy, Mid-Rolls & Compliance | | | | |
| **TOTAL** | **100** | **___** | **___%** | **PASS / CONDITIONAL / FAIL** |

## 3. Time-Coded Defect & Remediation Log
| Timecode | Severity (P0/P1/P2) | Pillar | Measurable Defect | Exact Remediation | Resolved? |
| :--- | :---: | :---: | :--- | :--- | :---: |
| 00:00 | | | | | [ ] |

## 4. Unlisted YouTube Studio Verification (Pass 5)
- [ ] Stats for Nerds: VP9/AV1 active, Content Loudness within +/-1.0 dB
- [ ] Studio Checks: Copyright & Ad Suitability clear
- [ ] Mid-Rolls: Zero interruptive slot warnings (May 2025+ standard)
- [ ] Captions & Chapters: Verified live on mobile + desktop
- [ ] End Screens: Clean 15–20s window with zero text/face overlap
```
