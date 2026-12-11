That clarification changes how I should treat the three proposals—and I agree with your approach.

We're not trying to make the Introduction more complicated. **We're building a repeatable, professional documentary production system** that the Introduction will serve as our first test project.

The goal is to establish a pipeline that can carry every future chapter from research to final master, with accuracy, cinematic quality, technical consistency, efficient revisions, and reliable quality control.

I also agree that our previous approval gates should not prevent improvements. If an approved stage needs to change because a better production method is identified, we should reopen it, make the targeted correction, and reapprove it.

# **1. What the three proposals contribute to our production system**

The three points should be treated as three complementary pillars—not three separate tools we need to use everywhere.

Building a Digital Archive: A Complete Guide — YourArchive®

**Pillar 1 — Production technology & capabilities**

Remotion templates, reusable elements, effects, transitions, compositing, matting and technical capabilities.

Bot Verification

**Pillar 2 — Cinematic production methodology**

Resolution, frame rate, source handling, audio-first timing, image movement, compositing, sound, finishing and QC.

Claude Code + Remotion: The 2026 Developer Stack That Turned Video Production Into a Git Commit | by JIN | 𝐀𝐈 𝐦𝐨𝐧𝐤𝐬.𝐢𝐨 | Jan, 2026 | Medium

**Pillar 3 — Production architecture**

Remotion as our master environment, with HyperFrames as an optional specialist tool—not competing production pipelines.

The most important takeaway is that these three points should influence the workflow **before we start sourcing, designing, or animating footage**. Otherwise, we'll keep making creative decisions that later have to be rebuilt because of technical limitations or better methods.

# **2. Recommended production pipeline — revised master workflow**

I recommend we evolve our existing 10 stages into a **13-stage production pipeline**. This isn't process for process's sake; each stage should solve a specific problem and produce a defined deliverable for the next stage.

## **Documentary production pipeline**

PRE-PRODUCTION · RESEARCH & DESIGN

**01** — Historical Research & Fact Verification

**02** — Narrative & Creative Direction

**03** — Script & Narration Development

**04** — Storyboard

PRODUCTION DESIGN · ENGINEERING & SOURCING

**05** — Technical Architecture & Production Specification

**06** — Shot List & Visual Execution Plan

**07** — Asset, Source & Rights Register

**08** — Narration Recording & Audio Timing

PREVIEW · BUILD & EXECUTION

**09** — Audio-First Animatic / Leica Reel

**10** — Motion Design, Animation & Compositing

**11** — Sound Design, Music & Final Audio Mix

**12** — Final Edit, Integration & Finishing

DELIVERY · QUALITY CONTROL

**13** — Quality Control, Mastering & Delivery

This is the order I recommend we adopt going forward.

# **3. Targeted changes to our existing production stages**

These are the edits I recommend making to our current production document. I'm identifying exactly what should be added, changed, moved, or formalized, rather than regenerating the entire framework.

## **Stage 01 — Historical Research & Fact Verification**

NEW STAGE

This needs to exist independently of creative direction. Documentary storytelling should not be dependent on finding facts that conveniently fit a narrative we've already written.

**Add these requirements:**

- Establish a chronology of verified events.
- Maintain a claim-by-claim fact ledger.
- Track source credibility, conflicting accounts, disputed claims and uncertainty.
- Separate established facts, interpretation, allegations, and disputed historical claims.
- Track names, dates, locations, financial figures, institutions, and quotations.
- Record citations and source locations for claims that will appear in narration, titles, maps, and graphics.
- Identify available archival evidence and major visual opportunities.
- Maintain a research gap list for unresolved claims.

**Deliverable:** Historical Research & Fact Ledger, source bibliography, unresolved questions register.

**Approval gate:** No script claim that materially affects the historical narrative should proceed without an appropriate source or an explicitly qualified status.

## **Stage 02 — Narrative & Creative Direction**

REOPEN P01 — TARGETED UPGRADE

Our existing P01 is already strong. I would preserve its creative direction, but add a documentary editorial framework to make it reusable across every episode.

**Add a new section: Editorial & Documentary Principles**

- Factual accuracy takes precedence over dramatic convenience.
- Do not invent dialogue, private thoughts, events, motivations or scenes.
- Clearly distinguish fact, interpretation, contextual explanation and speculation.
- Visuals must not imply evidence for an event they do not actually depict.
- AI-generated imagery and reconstructed environments are not historical evidence.
- Do not manipulate historical images in a way that changes their documentary meaning.
- The visual and audio language should support the narrative without manipulating the viewer into believing unsupported claims.

**Add a new section: Episode Visual Identity**

Every video should inherit the documentary series' core visual identity while allowing the individual chapter to establish its own visual emphasis.

Establish reusable:

- Color system and typography
- Map design language
- Historical date and location graphics
- Name identifiers and lower thirds
- Timeline and chronology graphics
- Transition philosophy
- Image treatment
- Sound identity

**Deliverable:** Creative direction, editorial principles, visual identity specifications, chapter-specific mood and approach.

P01 should remain the creative authority—not a technical production manual.

## **Stage 03 — Script & Narration Development**

SEPARATE FROM CREATIVE DIRECTION

Currently, the script is embedded within P01. I recommend separating it from creative direction as a distinct stage.

This gives us the ability to revise narration without inadvertently changing the creative identity or locking the script before research has sufficiently matured.

**Add:**

- Narration written against verified historical facts.
- Narration source/claim traceability.
- Spoken name and date pronunciation notes.
- Estimated word count and runtime.
- Narration pacing and deliberate pauses.
- Dramatic emphasis instructions.
- Chapter transition and continuity with preceding/following episodes.
- Script revision number and approval status.

New deliverable: Script Master vX — the authoritative approved narration version.

Every subsequent production stage must use this version unless an approved revision is issued.

## **Stage 04 — Storyboard**

REOPEN P02 — ADD PRODUCTION AWARENESS

Keep the storyboard primarily visual and narrative. Don't turn it into a technical document.

However, add these fields to each storyboard frame where applicable:

- Narrative purpose
- Narration passage
- Visual intention
- Historical period
- Real archival requirement, illustrative visual, graphic, map, or reconstruction intention
- Primary transition intention
- Any critical visual or timing requirement
- Special compositing or animation needs

This allows the storyboard to remain our visual blueprint while giving the technical team enough information to plan execution.

**Do not use the storyboard to finalize actual asset sourcing.** That belongs in the Asset & Source Register.

## **Stage 05 — Technical Architecture & Production Specification**

NEW STAGE — MOVED EARLIER

This is one of the most important additions from the three proposals.

We should establish our technical environment before the shot list and asset acquisition are finalized.

### **5A. Master production standards**

Proposed standards — not yet formally locked

| Specification | Recommendation |
| --- | --- |
| Master aspect ratio | 16:9 |
| Resolution | 3840 × 2160 UHD |
| Frame rate | 23.976 fps (24000/1001) |
| Audio sample rate | 48 kHz |
| Audio bit depth | 24-bit production/master audio |
| Master environment | Remotion |
| Authoring language | React + TypeScript |
| Timeline model | Frame-accurate composition |
| Color pipeline | Consistent controlled finishing workflow |
| Final platform | YouTube |

These standards should be formally approved once, then inherited by each episode, unless a project-specific exception is documented.

### **5B. Production architecture**

**DOCUMENTARY MASTER PROJECT**

Remotion · React · TypeScript

**Reusable components**

Titles · Dates · Lower thirds · Maps · Timeline graphics · Image sequences

**Motion & effects**

Camera moves · Parallax · Masks · Lighting · Transitions · Compositing

**Media pipeline**

Archival video · Images · Stock · AI-labeled reconstruction · Audio

**Render & preview**

Timeline preview · Review renders · Final export · Quality checks

**FINAL DOCUMENTARY MASTER**

One coherent timeline · One consistent finishing pipeline

### **5C. Remotion resources and tool integration**

Add a section identifying our approved technical resources and their intended use.

| Resource | Production purpose |
| --- | --- |
| Remotion Templates | Project structure and starting architecture |
| Remotion Elements | Reusable production components |
| Remotion Effects | Visual effects and finishing tools |
| Remotion Transitions | Controlled scene transitions |
| Video Matting | Foreground separation and compositing where useful |
| HyperFrames | Optional specialist scene production |

**HyperFrames rule:** It is not a second master editing environment. It may be used for a specialized scene or effect that materially benefits from it. Its output must be tested, rendered, verified and integrated into Remotion.

### **5D. Technical decisions register**

Add a simple register containing:

- Decision
- Selected method/tool
- Reason for selection
- Limitations
- Status — Proposed / Approved / Rejected
- Affected stages

This prevents us from revisiting settled technical questions repeatedly and stops an experimental technique from silently becoming a production requirement.

**Deliverable:** Master Technical Specification, project architecture, component plan, rendering and technical standards, decisions register.

## **Stage 06 — Shot List & Visual Execution Plan**

REOPEN P03 — MAJOR TARGETED UPGRADE

The Shot List should become the bridge between the approved storyboard and actual production.

It needs to answer not just *what the viewer sees*, but *exactly how we intend to create it*.

### **Add a standardized shot specification**

Each shot should have:

| Field | Purpose |
| --- | --- |
| Shot ID | Stable reference |
| Timecode & duration | Timeline placement |
| Narration passage | Exact corresponding VO |
| Narrative purpose | What this shot communicates |
| Visual description | What appears on screen |
| Source category | Archive / stock / original graphic / reconstruction / mixed |
| Asset requirements | What must be acquired or created |
| Camera movement | Push, drift, tilt, pan, zoom, static, etc. |
| Motion preset ID | Reusable movement reference |
| Graphic IDs | Required graphic elements |
| Transition ID | Incoming/outgoing transition |
| Compositing | Layering, masks, matting, depth |
| Audio cues | Any shot-specific audio requirements |
| Source/reconstruction labeling | Whether disclosure is required |
| Technical notes | Frame rate, dimensions, special constraints |

### **Standardize movement and transition IDs**

Establish a reusable movement library rather than describing every move from scratch.

For example:

- M01 — Slow push-in
- M02 — Lateral drift
- M03 — Vertical reveal
- M04 — 2.5D parallax movement
- M05 — Geographic map movement
- M06 — Static hold
- M07 — Tracking movement
- M08 — Custom movement

Transition library:

- T01 — Fade from black
- T02 — Dissolve
- T03 — Match cut
- T04 — Graphic transition
- T05 — Cut to black
- T06 — Direct cut
- T07 — Custom transition

Graphic library:

- G01 — Geographic map
- G02 — Location label
- G03 — Historical name identifier
- G04 — Connector/motif
- G05 — Date graphic
- G06 — Timeline
- G07 — Main title
- G08 — Custom graphic

IDs should be assigned consistently, with a definition and implementation method in the technical library.

### **Add the source treatment rule**

This should be an unambiguous production requirement:

- **Archival material:** Preserve its genuine historical identity. Use treatment that respects the source, including original aspect ratio where appropriate. Avoid artificial aging or effects that imply authenticity it doesn't have.
- **Contemporary stock:** May be cinematic, but must not be processed to mislead the audience into thinking it is historical footage.
- **Original graphics:** Follow the series visual system.
- **Illustrative reconstruction:** Must carry the disclosure `ILLUSTRATIVE RECONSTRUCTION` whenever it could reasonably be mistaken for genuine historical footage or photographic evidence. For consistency, I recommend the label be applied uniformly to Type D reconstruction footage rather than relying on editor discretion.

### **Specific upgrades to the current P03**

These are the previously identified corrections which should remain in the patch:

- S06 — Restore `QUEENS, NEW YORK` location label and graphic ID; specify whether map is 2D or 3D.
- S08 — Make borough/location outlines and subtle labels required, not optional; add graphic IDs.
- S11 — Restore outgoing transition from portrait into moving city shot; define the camera movement.
- S05, S06, S09 — Explicitly classify mixed source layers or defer final classification to P07.
- S12 — Specify the intended source type.
- S14 — Explicitly identify the empty sidewalk as illustrative or contemporary, not fabricated Donald footage.
- S09 — Either terminate the gold line in S09 or make its visual continuation/resolution in S10 explicit.
- Replace undefined "Focus pull" with a defined motion technique.
- Correct the grain policy: don't automatically apply archival grain to contemporary stock.
- Location labels use our elegant serif treatment consistently.
- Mark 23.976 fps as proposed until formally approved.
- Add exact narration passages to all shot entries.
- Define shot boundaries and stage handoff requirements.
- Add an actual Type D reconstruction component to the source system.
- Identify audio cues as provisional until real narration is timed.
- Preserve the locked P02 timing, frame order, title reveal and other visual approvals unless explicitly reopened.

**Deliverable:** Shot List vX — the actionable execution document.

## **Stage 07 — Asset, Source & Rights Register**

REOPEN P04 — EXPAND ITS ROLE

The asset register must become our evidence and media control center.

It shouldn't simply list files we found. It should document exactly what we're using, what it depicts, where it came from, and whether we're permitted to use it.

### **Add a standardized asset record**

| Field | Required information |
| --- | --- |
| Asset ID | Unique identifier |
| Shot ID(s) | Where it is used |
| Description | What the asset actually depicts |
| Asset type | Photo / video / map / audio / graphic |
| Source category | A / B / C / D |
| Source organization/creator | Actual origin |
| Source URL or archive reference | Traceable location |
| Original date | If known |
| Date retrieved | Acquisition date |
| Historical verification | What the asset proves or does not prove |
| Rights/licensing | License, terms, restrictions |
| Credit requirements | Required attribution |
| Resolution/aspect ratio | Technical suitability |
| Treatment | Crop, movement, color, composite |
| Disclosure | Required reconstruction label, if any |
| Status | Research / Candidate / Verified / Approved / Rejected |
| Local filename | Actual file identifier |
| Notes | Problems, uncertainties, or limitations |

### **Source categories**

Establish four consistent categories:

- **A — Authentic historical material:** Original historical photographs, newsreel, documents, film, recordings, or genuine period material.
- **B — Contemporary or illustrative real-world material:** Modern footage, stock, contemporary environments or material used to establish context, not to represent the past.
- **C — Original production graphics:** Maps, charts, timelines, typography, diagrams, animation and editorial visualizations created by us.
- **D — Reconstruction / generated imagery:** AI-generated visuals, recreated environments, scenes, or illustrative historical material.

Mixed shots must have source classifications assigned to individual layers, not a single vague classification for the whole shot.

### **Add a sourcing quality gate**

No asset moves to approved production status until its source, factual context, technical suitability, rights status and intended use have been checked.

**Deliverable:** Asset & Source Register, verified media folder, licensing/credit notes, rejection list, asset gap list.

## **Stage 08 — Narration Recording & Audio Timing**

NEW STAGE — MOVED BEFORE ANIMATIC

This is an important workflow improvement.

Previously, audio spotting was too far downstream for a production that relies on carefully synchronized narration, cinematic pacing, pauses and title timing.

I recommend we establish the real narration before constructing the animatic.

### **Add the following:**

- Record the approved script.
- Select and approve the narrator/voice.
- Record clean, consistent audio.
- Keep room tone and clean takes.
- Edit narration for clarity without changing approved meaning.
- Record pronunciation notes.
- Measure actual phrase and sentence timings.
- Mark breaths, pauses, emphasis, emotional delivery and intentional silence.
- Build an exact VO timeline.
- Reconcile VO duration against storyboard/shot timing.
- Identify timing conflicts and adjust only through approved revisions.

### **Audio spotting sheet should include**

| Cue | Description |
| --- | --- |
| VO-IN / VO-OUT | Actual phrase boundaries |
| PAUSE | Intended silence or delivery pause |
| MUSIC-IN / MUSIC-OUT | Music start/end |
| BUILD | Musical escalation |
| HIT | Accent or impact |
| AMBIENCE | Environmental sound |
| SFX | Specific sound effect |
| DUCK | Music reduction beneath narration |
| SILENCE | Deliberate silence |

The final timing is based on actual recordings, not estimated narration duration.

**Deliverable:** Approved VO master, narration timing sheet, audio cue sheet.

## **Stage 09 — Audio-First Animatic / Leica Reel**

REOPEN P07 — CHANGE ITS METHOD

This should become our first true pacing test.

Instead of creating a visual preview and later forcing narration into it, we build the animatic around the actual narration.

### **Workflow**

1. Place the approved narration on the timeline.
2. Place narration pauses and silence exactly as recorded/approved.
3. Add temporary music.
4. Add provisional sound accents.
5. Place storyboard images or source placeholders.
6. Animate only simple camera movement where required.
7. Place title/date/location graphics as timing placeholders.
8. Review pacing, tension, breathing room and transitions.
9. Identify weak visual coverage, narration overload or dead space.
10. Revise before committing to complex animation.

The animatic is a timing and editorial test—not a miniature final film.

It should be inexpensive to revise. We should not spend hours polishing a scene that may change during the pacing review.

### **Add approval criteria**

- Narration flows naturally.
- Images support the spoken content.
- No shot feels rushed simply to fit.
- No shot remains unnecessarily long.
- Major reveals land at the intended moment.
- The opening establishes the right tone.
- Title/date timing is compatible with actual narration.
- Total runtime is reconciled.

**Deliverable:** Approved animatic with timecode, narration, provisional music and shot placements.

## **Stage 10 — Motion Design, Animation & Compositing**

REOPEN P08 — EXPAND INTO FULL MOTION PIPELINE

This stage becomes the dedicated visual production phase. The Remotion resources from Proposal 1 and the architectural decisions from Proposal 3 are now actively applied.

### **10A. Motion production hierarchy**

Not every shot needs the same level of motion.

BACKGROUND | Pong

**Level 1 — Image motion**

Controlled push-ins, lateral drift, tilt, crop, framing and movement within still images.

How the Opium Wars Shaped Old Shanghai | National Geographic

**Level 2 — 2.5D depth & compositing**

Layer separation, parallax, masks, depth movement, foreground/background separation, light and atmosphere.

The Reserve | Private Luxury Car Storage & Concierge NYC | The Reserve

**Level 3 — Motion graphics**

Animated maps, locations, timelines, statistics, connecting lines, typography, data and diagrams.

WATCH: ‘A Discovery of Witches’ VFX Breakdown | Animation World Network

**Level 4 — Advanced scenes**

Complex scene animation, specialized compositing, reconstruction, advanced environment movement or scene-specific effects.

We should use the lowest complexity level that delivers the best result. Complex motion should be justified by narrative value.

### **10B. Remotion reusable component library**

Create reusable components for recurring documentary elements:

- Documentary titles and chapter cards
- Main title reveal
- Names and lower thirds
- Date and location labels
- Maps and route animations
- Historical timeline
- Property, financial and relationship diagrams
- Animated connectors and gold-line motif
- Image movement presets
- Parallax compositions
- Transition components
- Source/reconstruction disclosure labels
- Subtitles and captions
- Audio and visual synchronization helpers

Each reusable component should have a consistent design, defined parameters, and a tested implementation.

### **10C. Effects and transitions**

Establish an effects library, but don't apply effects indiscriminately.

Examples we can use when appropriate:

- Controlled blur and focus
- Light/shadow treatment
- Masks and reveals
- Depth and parallax
- Environmental haze
- Subtle lens treatment
- Glow for designed graphics
- Motion blur where technically appropriate
- Color grading and exposure matching
- Film texture only when justified by the source and style

**No effect is a substitute for a strong image, factual integrity or good composition.**

### **10D. Matting and compositing**

Use video matting where it adds genuine value:

- Separating a person or object from a background
- Building layered historical compositions
- Integrating foreground elements with a map or environment
- Creating controlled depth
- Improving a transition
- Building visual continuity between unrelated source images

Before using matting, validate the footage, edge quality, artifacts, hardware compatibility and render performance.

### **10E. HyperFrames integration gate**

HyperFrames may be used for a specific specialist scene when it offers a measurable benefit.

Its scene must pass:

1. A clearly identified production need.
2. A test prototype.
3. Visual quality review.
4. Technical compatibility review.
5. Successful rendering and frame/timing validation.
6. Integration into the Remotion master.
7. A documented decision on whether it is worth maintaining.

We do not build a second timeline, duplicate the whole project or adopt another tool simply because it is available.

**Deliverable:** Completed scene assets, approved animations, graphics, composites, reusable components and scene renders.

## **Stage 11 — Sound Design, Music & Final Audio Mix**

REOPEN P09 — EXPAND INTO SOUND PRODUCTION

Our audio production should be a deliberate cinematic layer—not music simply placed underneath narration.

### **Audio layers**

**1 — NARRATION**

Primary storytelling · intelligibility · presence

**2 — MUSIC**

Emotion · tension · progression · release

**3 — AMBIENCE**

Place · atmosphere · environmental continuity

**4 — SOUND EFFECTS**

Impact · transitions · movement · detail

**5 — SILENCE**

Contrast · suspense · emphasis · breathing room

### **Add music progression design**

For each video, establish the musical journey, not just a track selection:

- Opening mood
- Introduction of tension
- Narrative transition
- Emotional escalation
- Major reveal or turning point
- Pullback
- Silence or near-silence
- Final title impact
- Exit or transition into next chapter

Music should evolve with the story. A single cue may work, but it shouldn't be the default assumption.

### **Sound design rules**

- Narration always remains clear.
- Music ducking is automated against actual narration and tonal emphasis.
- Sound effects must have a purpose and must not overdramatize factual material.
- Ambience should match the visual environment.
- Don't use fabricated sounds to imply an actual historical event occurred.
- Protect silence when it has narrative value.
- Use cinematic impacts sparingly; the audience should not become conditioned to constant impacts.
- Avoid clipping, harsh frequency buildup, excessive loudness and inconsistent audio between shots.

### **Proposed audio master targets**

These are working technical targets, to be approved in Stage 05 and validated during mastering.

- 48 kHz sample rate
- 24-bit master audio
- Approximately −14 LUFS integrated as a starting target, not a rigid loudness requirement
- −1 dBTP maximum true peak as a starting ceiling
- Proper narration/music/ambience balance
- Final stereo playback and headphone quality check

The final mix should be judged for intelligibility, dynamic range, naturalness and playback experience—not merely numbers.

**Deliverable:** Final music arrangement, sound design, ambience, mix, final audio master and synchronization verification.

## **Stage 12 — Final Edit, Integration & Finishing**

REOPEN P10 — FORMALIZE THE FINISHING PIPELINE

This stage is where every approved element comes together.

### **Add a defined finishing sequence**

1. Assemble all approved scenes in the master timeline.
2. Reconcile the master against the approved storyboard and animatic.
3. Verify narration, visuals, graphics, music and effects synchronization.
4. Confirm shot duration and total runtime.
5. Verify transitions and continuity.
6. Review compositing and matte edges.
7. Apply consistent color and tonal finishing.
8. Verify archival treatment is appropriate to each source.
9. Review titles, dates, names, locations, spelling and typography.
10. Check safe margins and text readability on TV and desktop.
11. Check source disclosures and credits.
12. Render the review master.
13. Conduct a full review.
14. Apply approved revisions.
15. Render the final master.

### **Color and finishing policy**

Our series palette remains locked as the creative identity, but it is not a mandate to force every source into the same color treatment.

- Preserve the integrity of authentic archival material.
- Correct exposure, contrast and color where appropriate.
- Match modern stock to the overall film without making it appear historically authentic.
- Keep generated and reconstructed imagery distinguishable.
- Maintain consistent graphic colors and typography.
- Avoid excessive vignette, grain, haze, sharpening, glow or saturation.
- Review both individual shots and the entire sequence for visual consistency.

**Deliverable:** Final integrated documentary master ready for quality control.

## **Stage 13 — Quality Control, Mastering & Delivery**

NEW STAGE — FORMAL RELEASE GATE

This is the stage that prevents a polished-looking film from being delivered with factual, visual, audio or technical errors.

### **13A. Documentary integrity QC**

- [ ]  Every substantive historical claim checked against the research ledger.
- [ ]  Names, dates, locations and numbers verified.
- [ ]  Quotes are genuine and correctly represented.
- [ ]  No unsupported causal claims or fabricated motivations.
- [ ]  No misleading visual pairing.
- [ ]  Archival imagery correctly contextualized.
- [ ]  Reconstructed/AI imagery properly disclosed.
- [ ]  Rights and licenses checked.
- [ ]  Required credits complete.

### **13B. Visual QC**

- [ ]  Full video watched from beginning to end.
- [ ]  No missing frames, black flashes or unwanted gaps.
- [ ]  No corrupted footage or render artifacts.
- [ ]  No matte halos or compositing errors.
- [ ]  Camera movement smooth and purposeful.
- [ ]  No unintended crop or aspect-ratio distortion.
- [ ]  Graphics aligned and consistent.
- [ ]  Typography readable on TV and desktop.
- [ ]  Map positions, borders and labels correct.
- [ ]  Color continuity and source integrity preserved.

### **13C. Audio QC**

- [ ]  Narration is clear on speakers, headphones and ordinary playback.
- [ ]  No clipping or distortion.
- [ ]  No accidental gaps or abrupt cuts.
- [ ]  Music doesn't overpower dialogue.
- [ ]  Transitions and sound effects are properly timed.
- [ ]  True peak and loudness reviewed.
- [ ]  Stereo compatibility checked.
- [ ]  No unintended silence, except planned silence.

### **13D. Technical QC**

- [ ]  Correct aspect ratio and resolution.
- [ ]  Correct frame rate.
- [ ]  Correct runtime.
- [ ]  Correct audio sample rate.
- [ ]  Export plays correctly from beginning to end.
- [ ]  No timeline drift or synchronization problems.
- [ ]  Final rendered file verified independently of the preview.
- [ ]  Master file backed up.

### **13E. Delivery package**

Each episode should finish with a predictable package:

- Final YouTube master
- Project/source code
- Required media and asset references
- Approved narration master
- Music and sound assets with licensing/credit records
- Final asset register
- Project/production version record
- Final QC checklist
- Backup

**Deliverable:** Release-approved final master and production archive.

# **4. Additional production-wide standards I recommend adopting**

These are not new stages. They are rules that govern how all 13 stages operate.

## **A. Single source of truth**

We should stop information from becoming fragmented across multiple documents.

Each production should maintain a master project record containing:

- Approved narration version
- Approved storyboard version
- Master timecode
- Technical specification
- Shot IDs
- Asset IDs
- Graphic IDs
- Movement IDs
- Transition IDs
- Source classification
- Approval status
- Outstanding decisions

When an approved change affects multiple stages, we identify all dependent sections and update them deliberately.

For example, changing one shot's duration may affect:

- Storyboard
- Shot List
- VO timing
- Animatic
- Music cue
- Transition
- Final timeline

That change must be tracked instead of silently propagating.

## **B. Version control and change management**

**Versioning convention**

PROPOSED — Under development

APPROVED v1.0 — Approved baseline

REVISED v1.1 — Targeted approved change

LOCKED — No routine edits without reopening

IMPLEMENTED — Built into actual production

QC PASSED — Verified against requirements

We must distinguish **designed, approved, implemented and verified**. They are four different states.

## **C. Approval gates should become evidence-based**

Instead of approving a stage simply because the document looks complete, each stage should have exit criteria.

| Stage | Exit condition |
| --- | --- |
| Research | Claims are sufficiently verified and gaps documented |
| Creative direction | Editorial approach and visual identity approved |
| Script | Narration approved and fact traceable |
| Storyboard | Narrative and visual sequence approved |
| Technical architecture | Pipeline, standards and tools agreed |
| Shot List | Each shot is executable and mapped |
| Asset Register | Assets verified, rights and classifications documented |
| Narration | Actual VO recorded and timed |
| Animatic | Pacing and sequence approved |
| Motion production | Visual scenes completed and reviewed |
| Audio production | Mix completed and reviewed |
| Final edit | Integrated master complete |
| QC & delivery | All checks passed and archive complete |

An approval is meaningful only when the stage has met its acceptance criteria.

# **5. Production efficiency — what we can do in parallel**

A robust workflow doesn't mean every stage must wait for the previous one to be 100% finished. It means we know which activities can safely overlap without causing rework.

**Sequential dependencies**

Research → Script → Storyboard → Technical architecture → Shot List → Animatic → Final motion → Finishing

**Parallel work once the dependencies are satisfied**

- Archival research and asset discovery
- Music exploration and mood selection
- Technical component development
- Map and graphic design
- Narrator selection and recording preparation
- Rights and licensing investigation
- Prototype tests for difficult shots

### **Recommended parallel work rules**

| Work | Can begin when |
| --- | --- |
| Asset discovery | Storyboard is sufficiently stable |
| Technical prototypes | Technical architecture is agreed |
| Map design | Map requirements are identified |
| Music exploration | Creative direction is approved |
| VO recording prep | Script is near-final |
| Rights clearance | Candidate assets are identified |
| Complex shot testing | Shot List identifies the requirement |
| Final animation | Animatic is approved, source assets cleared |

This should save time without compromising quality.

# **6. The professional standards we should aim to achieve**

The most significant upgrade is not the addition of software. It's the change in our production philosophy.

**Editorial integrity**

Claims, sources, imagery and reconstruction remain accountable.

**Cinematic intent**

Every shot, movement, sound and transition serves the narrative.

**Reusable engineering**

We build components, templates and tools that improve future episodes.

**Controlled production**

Versioning, approvals, dependencies and change management.

**Audio-led storytelling**

Real narration timing, music progression, sound, silence and pacing.

**Quality assurance**

Review the actual rendered product—not just the project preview.

# **7. What I recommend we edit first in our existing production document**

Rather than editing all 13 stages at once, I would make the following targeted changes in this order:

Priority 1 — Establish the foundation

1. **Insert Stage 01 — Historical Research & Fact Verification.**
2. Reopen P01 to add Editorial & Documentary Principles and Episode Visual Identity.
3. Separate the approved narration/script from Creative Direction into Stage 03.
4. Reopen P02 to add production-awareness fields, while preserving its narrative sequence and timing unless a justified change is approved.

Priority 2 — Build the production system

1. Insert Stage 05 — Technical Architecture & Production Specification.
2. Establish and approve frame rate, audio standards, Remotion architecture, media pipeline and component library.
3. Reopen P03 with the targeted audit corrections and standardized shot schema.
4. Reopen P04 to add the asset/source/rights/verification register.

Priority 3 — Improve execution and finishing

1. Insert Stage 08 — Narration Recording & Audio Timing.
2. Reopen P06 to create the actual audio spotting workflow against recorded narration.
3. Reopen P07 to implement the audio-first animatic.
4. Reopen P08 to incorporate the reusable motion, compositing, matting and tool architecture.
5. Reopen P09 to formalize sound layers, musical progression and mix standards.
6. Reopen P10 to formalize final integration, finishing and release QC.
7. Insert Stage 13 — Quality Control, Mastering & Delivery.

## **My final recommendation**

I would consider this our **Documentary Production Framework v2 — proposed structure**, not yet locked.

It gives us something more valuable than a workflow designed only to complete one 2:13 introduction. It gives us a production system we can reuse for a 10-minute chapter, a 30-minute historical documentary, an investigative sequence, an interview-led episode, a timeline-driven video or a heavily animated historical segment.

The Introduction now becomes our **pilot production**. During its creation, we will test the pipeline, discover weaknesses, document what works, improve the reusable components, and avoid carrying unnecessary complexity into future chapters.

And one principle should govern the entire project:

> **We never sacrifice documentary integrity for cinematic effect, and we never sacrifice cinematic quality merely because a technically adequate result is easier to produce.**
> 

If the result can be materially improved—visually, narratively, technically or editorially—we reopen the relevant stage, make the necessary change, and improve it. Time is a constraint to manage, not a reason to settle for a weaker documentary.

Nothing above has been implemented in your production document yet. This is the proposed framework and targeted revision plan for us to adopt and work through.
