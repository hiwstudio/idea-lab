# Projects — the routing table

What the lab is allowed to route an idea *to*. If it is not here, the honest answer is
"nothing we run."

Drafted from `AlltronOS/2-Projects/`, `AlltronOS/5-Brands/` and the repo READMEs on this
machine — **corrections welcome, this is the file that decides routing quality.** AlltronOS
stays the full picture; this is the compact version an agent reads in one gulp.

## Channels / brands — things that publish

| Brand | What it makes | Takes ideas about |
|---|---|---|
| **Human Is Weird** | Animated evolutionary-psychology explainers. "Ancient brain. Modern problems." Flagship. Includes Stick HIW sub-brand. | Explainer structure, hooks, retention, animation style, character work |
| **Warriors at War** | Combat sports (MMA/boxing), daily clips and WAR RANKED Shorts. Current home: `channel/channels/warriors-at-war/`. | Combat storytelling, clip selection, ranking, source verification, packaging |
| **Throughcut** | Finished standalone sections of long-form conversations; current editable production through CutLab. | Passage selection, supporting visuals, thumbnails, Shorts and release workflow |
| **All Tron** | Car-engineering explainers plus POV and acoustic-ranking experiments. | Automotive research, sound selection, explainers, ranking and packaging |
| **mackexplains7** | Explainer channel. Voice profile + channel. | Explainer formats, shorts, hooks |
| **SystemLab** | Educational media about AI, automation, and the systems behind modern work. | Systems/AI content, talking-head or screen formats, thought-leadership |
| **Smart System Guy** (owner-defined; setup pending) | Founder's personal brand: practical systems teaching, real builds and product demonstrations for creators/founders, small businesses and learners. Distinct from SystemLab. | Personal positioning, build stories, useful systems demonstrations, product discovery and future courses |
| **Hidden History** (`shortvidcreate/`) | Automated vertical shorts, cinematic African hidden history. | Short-form pipelines, vertical framing, cinematic stills-to-video |
| **SeatPass / Access Club** | Ticket / access brands, Debby-Tickets-side operations. | Marketing copy, ads, conversion, landing pages |

## Channel operations

| Project | What it does | Takes ideas about |
|---|---|---|
| **Channel Workspace** (`channel/`) | YouTube ops hub for every channel: strategy, SEO, thumbnails, analytics logs, gated publishing, growth reviews. Engines are referenced, never touched. | Channel management, analytics + growth review, publishing workflow, YouTube APIs, competitor research, monetization |

## Production engines — things that make video

| Project | What it does | Takes ideas about |
|---|---|---|
| **HIW Studio / HW Studio** (`HIWstudio/`) | Multi-channel video production studio; Human Is Weird is one channel it serves. Existing shared production craft/tools; channel-specific visual styles and formats lock only by explicit owner assignment. | Creative production briefs, animation, timing, character work, render approach, new content experiments |
| **Cinematic Content** (`cinematic-content/`) | Cinematic architectural storytelling. Brief / photos → calm cinematic tour. | Camera moves, Ken Burns, ambient sound, architectural framing |
| **Cinematic AI Production** (`cinematic-ai-production/`) | **EMPTY — stand up next.** Original-world AI short films (character fiction), capability-first 6s I2V. Not architecture (that's Cinematic Content), not bible factories, not a life-dump channel. | Shot feasibility, character lock, AI-native shot lists, 2–12 min original-IP shorts |
| **Viral Clip Engine** (`content/creathor/viral-clip-engine/`) | **IN PRODUCTION.** Long video → vertical clips. Local download + faster-whisper + moment selection, renders 9:16 in blur/center/split/face with burned subtitles and a hook overlay. Dashboard; deliverables versioned as `Cut reframe vN`. | Clip selection, reframing, caption style, hook cuts, clip scoring, shorts packaging |
| **Clipinn** (`content/creathor/clipinn/`) | **IN PRODUCTION.** Captions-only analysis → numeric rubric scoring (`RUBRIC_WEIGHTS`, `CLIP_QUALITY_BAR`) → downloads only the selected segments. Sentence-snapped boundaries, adaptive vision pass, SQLite state, idempotent stages. | Clip selection rubrics, quality gates, hook/self-containment scoring, cheap sourcing |
| **CutLab** (`content/CutLab/`) | **Operational EDL-first editor/renderer**, current route for All Tron explainers and Throughcut. It is not an autonomous sourcing engine; Clipinn/Viral Clip Engine retain their clipping roles. Verified against the channel engine registry 2026-10-04. | Editable timelines, exact previews, video/audio review, render and QA |
| **Recap Engine** (`content/Recapsystem/`) | Movie/story recaps. | Recap pacing, narration, spoiler structure |
| **Viral Clip Engine** | Long-form → viral clips, versioned deliverables. | Clip scoring, retention hooks, shorts packaging |
| **MixFix Engine** | Audio/video mixing and repair pipeline. | Audio treatment, loudness, sound design |
| **GRID / Node Production OS** (`node-production-os/`) | Existing cross-project node canvas with capability-declared adapters and SQLite layout storage. Distinct from the founder's PRO OS. | Graph views, adapters, asset lineage and canvas workflow |
| **Remotion Hub** (`remotion-hub/`) | Single source of truth for all Remotion work + motion template library. | Motion design, transitions, text animation, reusable templates |

## Tools & systems — things that are not video

| Project | What it does | Takes ideas about |
|---|---|---|
| **Production OS** (`PRO OS/`) | Founder-created portfolio operating layer; setup handoff prepared 2026-10-04. Coordinates existing project operators, founder attention and verified next actions. | Priorities, operational state, handoffs, production cadence and evidence reviews |
| **Scientist** (`scientist/`) | Agent-agnostic deep research lab, evidence loops. | Research method, evidence handling, confidence |
| **Builder** (`builder/`) | Execution half — turns Scientist reports into work. | Task breakdown, execution workflow |
| **Knowledge Engine** (`knowledge/`) | Shared KB for every agent. | Memory, retrieval, agent conventions |
| **AlltronOS App** (`agent-os/`) | Central workspace: projects, agents, second brain, chat, terminal. | App UX, dockable layouts, agent UI |
| **FlowDeck** (`FlowDeck/`) | Batch asset / character generation. | Image generation, batching, consistency |
| **Digital Identity OS** (`UGC/`) | Persistent digital people — face, home, memories, relationships. | Character consistency, persona modelling, UGC |
| **MIRAGE** (`miragestudio/`) | Studio app. | — |
| **Graphify** | Any input → persistent knowledge graph. | Knowledge graphs, code/document understanding |
| **CaptureEngine** (`capengine/`) | Tray screen recorder, QSV, DXGI capture. | Screen capture, encoding, performance |
| **Slat** (`Slat/`) | CMUX-style terminal workspace for Windows, built for running agents. | Terminal UX, agent orchestration UI |
| **Voice to Text** (`voice-to-text/`) | F9 dictation tool. | Dictation, audio capture, hotkeys |
| **UI Library** (`ui-library/`) | Central UI/UX design intelligence. | Interface design, visual systems |
| **Vico Invest** (`vico/`) | Investment product. | Fintech UX, data display |
| **Nature's Gourmet** (`natures-gourmet/`) | Nigerian wellness brand, single-page e-commerce. | E-commerce, landing pages, brand sites |
| **Viral Banana** (`viralbanana/`) | Agency: content engine, CRM, delivery SOPs. | Client delivery, SOPs, agency ops |
| **Debby Tickets** (`debby/`) | Ticketing operations. | Ticketing, ops automation |

## Routing notes

- **Techniques usually belong to an engine, not a brand.** "Faster cuts" is a CutLab or
  Remotion Hub technique that several channels then use — routing it to one channel buries it.
- **A brand-level idea is about what to say**; an engine-level idea is about how it gets made.
- If it fits nowhere, say so. "Nothing we run" is a valid, useful verdict and keeps this list
  from turning into a place where every idea finds a polite home.
