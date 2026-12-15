# Production-Grade YouTube Long-Form Video QC Benchmark Framework

> [!NOTE]
> **Calibration Reference:** This framework was developed after reviewing [Founder-Introduction.mp4](file:///E:/PROJECTS/GITHUB/az4mary/YouTube/Odd_Wiring/PERFORMANCE%20REVIEW/Expert_Contracts/Founder-Introduction.mp4) (`00:46`, `1920×1080`, `30.00 fps`, H.264 @ `14,123 kbps`, Audio `187 kbps`, `80.2 MB`). Section 5 applies this framework directly to that video as a live calibration audit to distinguish **channel strengths to standardize** from **gaps that would fail at long-form scale (8–30+ min)**.

---

## 1. QC Decision Gates & Scoring Architecture

A production-grade YouTube long video passes QC **only** when it clears both **(A) Hard P0 Auto-Fail Gates** and **(B) Weighted 100-Point Craft Score**. High motion-graphics polish cannot compensate for untreated webcam audio, broken keying, or copyright risk—and pristine camera footage cannot compensate for flat 10-minute pacing.

### Release Status Thresholds

| Decision | Criteria | Action |
| :--- | :--- | :--- |
| **PASS (Production-Grade)** | **0 P0 Blockers**, **0 unresolved P1s**, Total Score **≥ 90 / 100**, and **no pillar below 75%** | Approved for YouTube upload & packaging |
| **CONDITIONAL PASS** | **0 P0 Blockers**, Total Score **80–89 / 100**, max **3 P1s** (isolated, fixable in < 2 hrs) | Fix listed timecodes; delta-QC only those ranges |
| **FAIL (Rework)** | **≥ 1 P0 Blocker**, OR Total Score **< 80 / 100**, OR **any pillar < 65%** | Return to edit/audio/motion; full re-QC required |

### Defect Severity Taxonomy
- **P0 — Blocker (Auto-Fail):** Viewer-breaking, platform-penalizing, or brand/legal-risk defect (e.g., clipping/distorted voice, A/V drift, misspelled brand/guest name, black frames, unlicensed music/footage, unreadable text, severe green-screen/roto tearing).
- **P1 — Major (Must Fix Before Release):** Noticeable craft drop that erodes perceived authority or retention (e.g., inconsistent capitalization across animation states, music competing with voice consonants, awkward PiP framing, YouTube CC/End-Screen collision, long static talking-head stretches).
- **P2 — Minor (Polish / Log for Next Sprint):** Subtle imperfection unlikely to cause viewer drop-off (e.g., missing micro-SFX on a minor transition, slight headroom variance, minor color warmth drift).

---

## 2. Hard Auto-Fail Gates (P0 Preflight Checklist)

Any **NO** below results in an immediate **QC FAIL** regardless of total score:

1. **Zero Technical Glitches:** No dropped/frozen/black frames, offline-media slates, render glitches, audio pops/clicks, or A/V lip-sync drift (`> ±40 ms`).
2. **Voice Intelligibility & Clean Gain:** Zero digital clipping (`True Peak ≤ -1.0 dBTP`), no sustained distortion/hum/buzz, and primary speech clearly intelligible at low phone-speaker volume.
3. **No Unmasked/Broken Compositing:** No visible matte holes, background bleed-through, harsh jagged haloing, or floating limb truncation on cutouts/PiP.
4. **Factual, Brand & Spelling Integrity:** Zero typos in on-screen names, company titles, numbers, units, URLs, phone numbers, or claims.
5. **Rights & Compliance Cleared:** Music, stock B-roll, fonts, icons, and third-party clips are licensed/cleared (YouTube Content ID safe) with zero watermarks.
6. **Complete Asset Delivery:** Final master matches agreed aspect ratio (`16:9`), clean start/end tails (no dead silence `> 1.5s` at head/tail), and verified sync with accompanying SRT/caption file.

---

## 3. Seven-Pillar Benchmark Rubric (100 Points)

| # | Pillar | Weight | Minimum Pillar Floor |
| :---: | :--- | :---: | :---: |
| 1 | Technical Delivery & Encoding Specs | **10 pts** | 8 / 10 |
| 2 | Audio Engineering & Sound Design | **20 pts** | 15 / 20 |
| 3 | Camera, Lighting, Color & Compositing | **15 pts** | 11 / 15 |
| 4 | Motion Design, Typography & Info Design | **15 pts** | 11 / 15 |
| 5 | Long-Form Pacing, Retention & Structure | **20 pts** | 15 / 20 |
| 6 | Editorial Accuracy & Brand Compliance | **10 pts** | 8 / 10 |
| 7 | YouTube Platform Safe Zones & Accessibility | **10 pts** | 7 / 10 |
| | **TOTAL** | **100 pts** | **90+ to Pass** |

---

### Pillar 1: Technical Delivery & Encoding Specs (10 pts)

| Metric | Production-Grade Benchmark (Pass) | Warning / Fail Threshold |
| :--- | :--- | :--- |
| **Resolution** | `3840×2160` (4K UHD preferred — forces YouTube VP9/AV1 higher-bitrate transcode) or native `1920×1080` (1080p) | `< 1080p`, upscaled low-res source (`≤ 720p` webcam stretched), or mismatched aspect ratio |
| **Frame Rate** | Constant Frame Rate (CFR): `23.976`, `25`, `29.97/30`, or `59.94/60 fps` matching source footage | Variable Frame Rate (VFR), judder from 24→30 pulldown, or mixed-fps stutter |
| **Video Codec & Bitrate** | H.264 High Profile (`4:2:0`, 8-bit) or H.265/ProRes 422 master; **1080p30: 12–20 Mbps**, **4K30: 35–60 Mbps** | `< 8 Mbps` for 1080p (causes gradient banding in dark/teal backgrounds!) |
| **Color Space** | Rec.709 (`1-1-1` NCLC tags verified), progressive scan (`p`), square pixels (`1:1`) | Untagged/Rec.601 gamma shift, washed-out blacks, interlaced combing |
| **Audio Stream** | AAC-LC `320 kbps` (or `256 kbps` min), `48 kHz`, Stereo | `< 192 kbps`, `44.1 kHz` mismatch, or mono panned to one channel |

---

### Pillar 2: Audio Engineering & Sound Design (20 pts)

> [!IMPORTANT]
> On YouTube long-form videos, **viewers forgive average video faster than bad audio**. Room echo, harsh sibilance, or competing music causes severe retention drop-off after minute 2.

| Metric | Production-Grade Benchmark (Pass) | Warning / Fail Threshold |
| :--- | :--- | :--- |
| **Integrated Loudness** | **-14.0 LUFS (±1.0 LU)** (YouTube normalization target) | `< -18 LUFS` (quiet on mobile) or `> -12 LUFS` (YouTube turns down + crushes dynamics) |
| **True Peak** | **≤ -1.0 dBTP** (ideal `-1.5 dBTP` headroom for AAC encoding) | `> -0.3 dBTP` or any audible clipping |
| **Loudness Range (LRA)** | **4–8 LU** for spoken-word/educational long-form | `> 10 LU` (viewer constantly rides volume) or `< 3 LU` (fatiguing brickwall compression) |
| **Voice Recording Quality** | Close-mic clarity (lavalier/shotgun/dynamic); controlled room reflections (`RT60` perceived low); de-essed, clean low-end roll-off (`~80 Hz`); noise floor `≤ -55 dBFS` | Audible boxy room reverb, webcam/conferencing codec mud, plosives, or heavy AI-denoise "underwater" artifacts |
| **Dialogue-to-Music Separation** | Music bed sits **-18 to -24 dB below dialogue** (dynamic ducking / mid-side EQ carve at `1–4 kHz`), smoothly swelling only in pauses/transitions | Music swells over consonants or forces listener strain during soft syllables |
| **SFX & Soundscape** | Subtle, purposeful tactile SFX (`-14 to -22 dB` relative to voice) supporting major graphics, chapter cards, and transitions; zero repetitive stock-whoosh fatigue | Complete absence of sonic punctuation on dense motion graphics, OR loud/cheesy jarring SFX |
| **Long-Form Music Architecture** | Music tracks shift mood/stem across chapters (with deliberate **quiet/dry sections** for analytical depth so the ear resets) | Single 45-second corporate loop repeating unchanged for 15 minutes |

---

### Pillar 3: Camera, Lighting, Color & Compositing Integrity (15 pts)

| Dimension | Production-Grade Benchmark (Pass) | Warning / Fail Threshold |
| :--- | :--- | :--- |
| **Source Sharpness & Exposure** | Crisp focus on presenter's eyes; clean skin exposure (`55–70 IRE`); balanced key/fill + subtle hair/rim light separating subject from background | Soft/compressed webcam look placed beside razor-sharp 4K/1080p vector graphics (creates jarring "uncanny quality gap") |
| **Eyeglass / Specular Control** | Lighting angled (`~30–45°` off-axis) to eliminate monitor/ring-light glare on glasses | Constant bright white/blue screen reflections obscuring eyes |
| **Eye-Line & Framing** | Consistent direct-to-lens gaze (teleprompter centered on lens); eyes on upper-third line; comfortable headroom (`8–12%` from top of frame/PiP box) | Frequent off-camera glances down/sideways; excess empty headroom inside PiP cards; cropped chin/shoulders |
| **Keying / Roto / PiP Integration** | Clean matte edges with zero dark halos, green spill, or shoulder fade-offs; subject color temperature & black-levels matched to graphic background; framed PiP containers used whenever source lighting doesn't match background | Soft-feathered floating cutouts over dark backgrounds with visible rectangular vignettes or lens-flare orbs cutting across hair edges |
| **Visual Consistency (Long-Form)** | Stable white balance, exposure, and camera framing across jump cuts; A-roll cuts disguised via punch-ins (`105–115%` max without softness), B-roll, or graphic cutaways | Noticeable color jumps between takes or jarring jump-cut head-snaps |

---

### Pillar 4: Motion Design, Typography & Information Design (15 pts)

| Dimension | Production-Grade Benchmark (Pass) | Warning / Fail Threshold |
| :--- | :--- | :--- |
| **Visual-Verbal Sync** | Graphics appear on the exact spoken cue (`±0.2s`), reinforcing *meaning* (diagrams, Gantt charts, process flows, comparisons) rather than parroting every spoken word | Late/early pop-ins, or generic decorative text slides with no conceptual value |
| **Typography & Readability** | Max 2 font families; clear 3-level hierarchy (Eyebrow / Headline / Supporting data); readable on a **6-inch mobile screen** (`≥ 36–42 px` equivalent body/data labels at 1080p); contrast ratio `≥ 4.5:1` | Tiny chart footnotes, thin light-gray text on busy backgrounds, or overlapping text frames during sloppy cross-dissolves |
| **Animation Craft** | Consistent easing curves (smooth ease-out/quintic), clean masked reveals, intentional spatial continuity (morphing one chart into the next rather than hard resets) | Linear robotic keyframes, jarring animation-style mixing, or elements popping in without motivation |
| **State & Casing Consistency** | Exact spelling, casing, alignment, and kerning preserved across inactive → active → exit states | Casing/spelling jumps between states (e.g., `Mcdermott` → `McDermott`) |
| **Visual Freshness per Concept** | Each distinct spoken point receives a distinct visual beat or meaningful evolution of the current diagram | Reusing an identical unchanged visual across two different concepts |

---

### Pillar 5: Long-Form Pacing, Retention & Narrative Architecture (20 pts)

*This pillar separates a 45-second corporate promo from a production-grade 8–30 minute YouTube video.*

| Dimension | Production-Grade Benchmark (Pass) | Warning / Fail Threshold |
| :--- | :--- | :--- |
| **0:00–0:30 Hook & Promise** | Opens immediately on tension, stakes, or value proposition (`0:00–0:05`), confirms click-promise from title/thumbnail within `0:15`, establishes credibility quickly without a slow 30-second animated logo intro | Generic slow intro ("Hi, welcome back to my channel..."), 10s logo sting, or buried value proposition |
| **Macro Chapter Structure** | Clear narrative arc with **3–7 distinct chapters** (`2–4 min` each), clean visual chapter resets/lower-thirds, and open loops bridging chapter transitions | Monolithic rambling monologue with no signposting or progress markers |
| **Micro-Pacing & Pattern Interrupts** | Visual state changes every **6–15 seconds** (A-roll ↔ B-roll ↔ diagram ↔ PiP ↔ punch-in ↔ case-study example); tight editorial trim removing dead air, filler words (`um/uh`), and redundant phrasing | Static talking head or unchanged slide held `> 25–30 seconds` with zero visual movement |
| **Cognitive Load Balance** | Dense technical frameworks (e.g., EOT claims, BOQ breakdowns) paced with 1–2 second "breathing beats" after key numbers so viewers absorb the takeaway | Rapid-fire list dumps where complex charts vanish before a viewer can read them |
| **CTA & Ending Momentum** | Mid-roll/end CTAs earned via value delivered; **zero premature "sign-off cues"** ("Thank you very much" / "In conclusion") that trigger early viewer bounce; seamless handoff into the next video recommendation | Abrupt "Thank you very much" followed by a static 4-second business card |

---

### Pillar 6: Editorial Accuracy & Brand Compliance (10 pts)

| Dimension | Production-Grade Benchmark (Pass) | Warning / Fail Threshold |
| :--- | :--- | :--- |
| **Copy & Data Verification** | 100% pass on proper nouns, industry acronyms (`BOQ`, `EOT`, `FIDIC`, etc.), numerical math (e.g., budget shares sum to `100%`), and units (`m²`, `m³`) | Math doesn't add up, wrong units, or misspelled client/employer names |
| **Brand System Fidelity** | Approved logo lockup, clearspace, color hex codes, and consistent logo bug placement (auto-hidden during full-logo hero cards & outro) | Double logos on screen simultaneously, stretched marks, or off-palette accents |
| **Trust & Contact Verification** | URLs, emails, phone numbers, regional codes, and legal disclaimers (`"Illustrative Project"`) verified against live client properties | Unverified contact details, broken URLs, or unlabeled hypothetical figures presented as real client data |

---

### Pillar 7: YouTube Platform Packaging, Safe Zones & Accessibility (10 pts)

| Dimension | Production-Grade Benchmark (Pass) | Warning / Fail Threshold |
| :--- | :--- | :--- |
| **YouTube UI & Caption Safe Zones** | Bottom **15%** kept clear of essential titles/captions (reserved for YouTube CC & scrub bar); bottom-right corner (`20% W × 12% H`) clear for timestamp/watermark; outer **5% TV overscan** margin respected | Key captions/titles placed dead-center in bottom 15% where default YouTube CC covers them |
| **End-Screen Architecture** | Final **15–20 seconds** engineered specifically for YouTube End-Screen elements (dedicated empty slots for 1–2 clickable video/playlist cards + subscribe circle) while voiceover pitches the next video | Outro shorter than `5 seconds` (below YouTube's minimum end-screen duration) or text placed directly under end-screen overlay zones |
| **Subtitles / Accessibility** | Human-reviewed `.srt` / `.vtt` caption track delivered (not raw auto-captions) with accurate industry jargon and speaker readability; color-blind-safe chart contrast (pattern/label + color, not red/green alone) | Relying on YouTube auto-captions for technical accents/jargon (`ORYX GTL`, `Qatari Diar`, `BOQ`, `EOT`) |
| **Metadata Alignment** | Video chapters (`00:00` timestamps) match visual chapter cards; first 15s visually confirms Title + Thumbnail promise | Title/thumbnail overpromises or chapter timestamps drift from on-screen cards |

---

## 4. Operational 4-Pass QC Execution Protocol

For a **10–30 minute YouTube long video**, reviewing everything in one watch guarantees missed defects. Run four targeted passes:

```mermaid
flowchart LR
    A["Pass 1: Automated Preflight (2 min)<br/>Codec, CFR, LUFS, True Peak, Black Frames"] --> B{"P0 Tech Pass?"}
    B -- No --> F["REJECT TO EXPORT"]
    B -- Yes --> C["Pass 2: Eyes-Closed Audio Pass (1.25x)<br/>Voice clarity, ducking, reverb, pops, SFX"]
    C --> D["Pass 3: Muted Visual & Safe-Zone Pass (1.5x)<br/>Typography, casing, keying, CC/End-Screen grid"]
    D --> E["Pass 4: Full-Speed Viewer Pass (1.0x)<br/>Hook, pacing, retention, facts, sync"]
    E --> G{"Score >= 90 & 0 P0s?"}
    G -- Yes --> H["QC PASS: READY TO PUBLISH"]
    G -- No --> I["TIME-CODED REVISION LOG"]
```

1. **Pass 1 — Automated Preflight (ffprobe / ffmpeg / MediaInfo):** Verify resolution, CFR, bitrate, Rec.709 tags, Integrated Loudness (`-14 ± 1 LUFS`), True Peak (`≤ -1.0 dBTP`), and silence/black-frame anomalies.
2. **Pass 2 — Blind Audio Pass (Headphones + Phone Speaker Spot-Check):** Listen without video. Flag reverb, sibilance, music masking consonants, harsh cuts, and dead air. Test 30 seconds on a phone speaker at 40% volume.
3. **Pass 3 — Muted Visual & Overlay-Grid Pass:** Scrub with audio muted and a YouTube Safe-Zone overlay (bottom 15% CC zone + 20s End-Screen template) toggled on. Catch typos, state-change casing bugs, keying halos, and animation collisions.
4. **Pass 4 — Full-Speed Viewer & Fact Pass (`1.0x`):** Watch cold as a first-time YouTube viewer. Mark any moment your attention drifts (`> 15s` static visual), verify every spoken-vs-on-screen claim, and compute the final 100-point score.

---

## 5. Calibration Audit: `Founder-Introduction.mp4`

Applying this framework to [Founder-Introduction.mp4](file:///E:/PROJECTS/GITHUB/az4mary/YouTube/Odd_Wiring/PERFORMANCE%20REVIEW/Expert_Contracts/Founder-Introduction.mp4) demonstrates how the rubric grades a real deliverable—and pinpoints exactly what to **keep** vs. **upgrade** for long-form YouTube episodes.

### Measured Technical Profile
- **Container / Codec:** MP4 / H.264 (`1920×1080`, `30.00 fps` CFR, `14,123 kbps` video, `187 kbps` audio, `80.2 MB`, `00:46`).

### Pillar-by-Pillar Calibration Score

| Pillar | Score | Status | Evidence from `Founder-Introduction.mp4` |
| :--- | :---: | :---: | :--- |
| **1. Technical Delivery** | **8 / 10** | Pass | Strong 1080p30 CFR & crisp `14.1 Mbps` video bitrate (zero dark-gradient banding). Audio bitrate `187 kbps` is slightly below `256–320 kbps` master standard; 4K upscale/export recommended for YouTube VP9/AV1 advantage. |
| **2. Audio & Sound Design** | **12 / 20** | **Fail (<75%)** | Voice has noticeable untreated room reverb and muffled highs (conference/webcam mic profile). Orchestral strings swell into softer dialogue at `00:19–00:26`, `00:28–00:30`, and `00:40–00:41`. Missing subtle UI/transition micro-SFX to support the rich motion graphics. |
| **3. Camera, Lighting & Compositing** | **8.5 / 15** | **Fail (<65%)** | Sharp quality mismatch between crisp vector graphics and soft, low-res webcam presenter footage. Noticeable screen glare on eyeglasses throughout (`00:02–00:08`, `00:19–00:21`, `00:27–00:29`, `00:41`). Soft-feathered cutouts fade awkwardly at shoulders (`00:00–00:08`, `00:20–00:21`); bright lens-flare orb sits right on hair edge at `00:41`; excess headroom inside rounded-rect PiP (`00:27–00:29`, `00:40`). Circular PiP (`00:10–00:17`, `00:30–00:39`) is noticeably cleaner. |
| **4. Motion Design & Info Design** | **13.5 / 15** | **Benchmark** | **Standout strength.** Cohesive engineering blueprint brand system, crisp 3-stripe diagonal wipe (`00:09`), rhythmic employer ticker with matched B-roll (`00:10–00:17`), and **exemplary progressive data visualization** (`00:30–00:36`: Gantt → EOT Delay morph → Budget bars → % Share → BOQ Quantities). Minor deductions: brief title-overlap cross-dissolve at `00:03`; casing jump `Mcdermott` (`00:16`) → `McDermott` (`00:17`); unchanged wireframe reused across both `Engineering design` (`00:37`) and `Management consulting` (`00:39`). |
| **5. Pacing & Long-Form Structure** | **14 / 20** | Conditional | Tight 46s corporate trailer pacing (`~3–5s` per visual beat), but structured as a bio/intro rather than a YouTube retention hook. Scaling this exact cadence to 10+ minutes requires chapter resets, storytelling examples, and removing abrupt sign-offs ("Thank you very much" at `00:41`). |
| **6. Editorial & Brand Compliance** | **8.5 / 10** | Pass | Clean `ILLUSTRATIVE PROJECT` disclaimer (`00:30–00:36`), accurate `47% + 31% + 22% = 100%` math (`00:35`), disciplined logo-bug suppression on full-logo cards (`00:22–00:26`, `00:42–00:46`). Flagged: `Mcdermott`/`McDermott` casing defect (`00:16–00:17`), and verify intentionality of Canadian domain (`expertcontracts.ca`) paired with Saudi phone (`+966`) before template reuse. |
| **7. YouTube Platform & Accessibility** | **6 / 10** | **Fail (<75%)** | `"A NEW JOURNEY"` (`00:20–00:21`) sits directly in YouTube's lower-center CC subtitle zone. Outro card (`00:42–00:46`, `~4.5s`) is shorter than YouTube's `5–20s` End-Screen minimum and leaves no clear overlay zones for clickable video cards. No verified `.srt` for specialized Middle East / EPC terms (`ORYX GTL`, `Qatari Diar`, `BOQ`, `EOT`). |
| **CALIBRATION TOTAL** | **70.5 / 100** | **FAIL (for Long-Form)** | **Motion graphics are already Production-Grade (90%)**, but **source capture (camera/mic), compositing, and YouTube end-screen/CC architecture** must be upgraded before shipping long-form episodes. |

### Actionable Time-Coded Defect Log (`Founder-Introduction.mp4`)

| Timecode | Severity | Category | Issue & Required Fix |
| :--- | :---: | :--- | :--- |
| `00:00–00:41` | **P0 (for Long-Form)** | Audio / Mic | Untreated room reverb + muffled vocal clarity. **Fix:** Record future long-form episodes with a dedicated lavalier/dynamic mic (`48 kHz WAV`) + light acoustic treatment; apply corrective EQ + dereverb + `-14 LUFS` master. |
| `00:00–00:41` | **P1** | Camera / Glare | Low-res webcam softness + eyeglass screen reflections clash with 1080p vectors. **Fix:** Upgrade to 1080p/4K mirrorless or high-bitrate capture, add angled key light (`45°`) to remove lens glare, and standardize framed PiP containers rather than floating feathered cutouts. |
| `00:03` | **P2** | Motion | Brief overlapping fade between `"Shaik Faiazuddin"` and `"Contracts & project management"`. **Fix:** Complete exit mask 4–6 frames before next title enters. |
| `00:16–00:17` | **P1** | Typography | Casing mismatch: inactive row reads `Mcdermott` (`00:16`), active row jumps to `McDermott` (`00:17`). **Fix:** Standardize to `McDermott` across all states. |
| `00:19–00:26`, `00:28–00:30` | **P1** | Audio Mix | Strings swell slightly over softer spoken syllables. **Fix:** Sidechain/automate music bus `-3 to -5 dB` deeper under voice and carve `1.5–3.5 kHz` (`-2 dB`). |
| `00:20–00:21` | **P1** | Safe Zone / Roto | `"A NEW JOURNEY"` collides with YouTube's default bottom-center CC band; soft shoulder vignette fades awkwardly. **Fix:** Raise caption above bottom 18% safe line and frame presenter cleanly to bottom edge. |
| `00:27–00:29`, `00:40` | **P2** | Framing | Excess headroom inside rounded-rectangle PiP box. **Fix:** Scale/reposition presenter up ~10–15% to match circular PiP eye-line. |
| `00:39–00:40` | **P2** | Visual Design | `Management consulting` reuses the exact wireframe from `Engineering design` (`00:37`). **Fix:** Add a distinct visual beat (e.g., org/governance nodes or milestone dashboard) to preserve conceptual momentum. |
| `00:41` | **P2** | Compositing | Yellow-green background orb flare sits directly on top-left hair edge. **Fix:** Reposition flare off-axis or darken behind subject for clean hair separation. |
| `00:42–00:46` | **P1 (for Long-Form)** | YouTube End Screen | Outro is `~4.5s` (below YouTube's 5s minimum for end screens) with centered CTA text in overlay collision area. **Fix:** For long-form videos, design a dedicated 15–20s end-screen slate with clear left/right card zones and spoken next-video bridge. |

---

## 6. Reusable QC Sign-Off Template (Copy per Episode)

```markdown
### YouTube Long-Form QC Report
- **Video Title / File:**
- **Duration / Resolution / FPS:**
- **QC Reviewer / Date:**
- **Measured Audio:** Integrated ___ LUFS | True Peak ___ dBTP | LRA ___ LU

#### P0 Auto-Fail Gates (All must be PASS)
- [ ] Zero technical glitches / A-V sync verified
- [ ] Clean voice intelligibility & True Peak <= -1.0 dBTP
- [ ] Zero broken keying / compositing artifacts
- [ ] Zero spelling / brand / numerical errors
- [ ] All music, B-roll, and fonts rights-cleared
- [ ] Verified SRT/caption file & clean head/tail

#### Weighted Pillar Scorecard
- [ ] Pillar 1: Technical Delivery (___ / 10)
- [ ] Pillar 2: Audio & Sound Design (___ / 20)
- [ ] Pillar 3: Camera, Lighting & Compositing (___ / 15)
- [ ] Pillar 4: Motion & Info Design (___ / 15)
- [ ] Pillar 5: Long-Form Pacing & Retention (___ / 20)
- [ ] Pillar 6: Editorial & Brand Compliance (___ / 10)
- [ ] Pillar 7: YouTube Safe Zones & Accessibility (___ / 10)
- **TOTAL SCORE:** ___ / 100
- **FINAL VERDICT:** [ ] PASS  |  [ ] CONDITIONAL PASS  |  [ ] FAIL

#### Time-Coded Fix Log
| Timecode | Severity (P0/P1/P2) | Issue | Required Fix | Resolved? |
| :--- | :--- | :--- | :--- | :---: |
| 00:00 | | | | [ ] |
```
