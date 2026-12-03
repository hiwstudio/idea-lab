# HANDOFF — Long-Form Podcast Clip Channel (Pilot)

Build a new YouTube channel that publishes 15–25 minute themed assemblies cut from comedy
podcasts, and the engine mode that produces them. A themed assembly is one video built
around a single promise ("Teddy Roosevelt: The Wildest President Ever"), made of several
segments selected from one source episode and joined into one 16:9 file — not a single raw
excerpt. When this is done: a channel project exists in the Channel Workspace, MixFix has a
new `assembly` mode that turns a podcast URL plus a theme into a finished 16:9 video, nine
pilot videos are produced and packaged, and the first is published under an approval gate.

**Effort:** high. Phase 2 is **xhigh** — it adds a mode to a live multi-mode engine, and the
schema-contract and SQLite-CHECK traps there are easy to get subtly wrong.
**Executor:** Claude Fable 5 in Claude Code.
**Working directories (this build spans three repos):**
- Channel work: `C:\Users\ALLTRON\channel`
- Engine work: `C:\Users\ALLTRON\content\creathor\mixfix-engine`
- Research of record (read-only): `C:\Users\ALLTRON\idea-lab`

---

## Agent Operating Rules

Effort: high. Raise to xhigh only for phases marked as such in this document.

Act once you have enough information — don't over-plan, don't re-derive established
facts, don't narrate options you won't pursue. If a genuinely risky or irreversible
change is needed, stop and ask first.

Before reporting progress at any stop point, audit every claim against an actual
tool result from this session. Only report work you can point to evidence for.
If a test failed, a step was skipped, or something is unverified, say so plainly —
never round up to "done."

Autonomy boundary: within a phase, make routine implementation decisions yourself.
Pause only for: destructive or irreversible actions, real scope changes, anything
on the Do-Not-Touch list, and every phase stop point. Phase stop points are
mandatory — never continue past one without approval.

Delegate independent subtasks to subagents asynchronously where useful; monitor
them and intervene if one goes off track or is missing context.

Lessons: record durable lessons in the designated lessons directory — one lesson
per file, one-line summary at the top, update existing lessons in place rather
than duplicating. Consult existing lessons before starting each phase.

Reporting: write every stop-point report and the final summary as if the reader
saw none of the intermediate work — outcome first, then key supporting details,
then failures/open items. No internal shorthand, arrow chains, or working labels.
Do not narrate internal reasoning.

**Project-specific boundaries:**
- Never publish, upload, or make any video public without an explicit approval in that
  session. The Channel Workspace upload path defaults to **public immediately** — treat
  every invocation of it as irreversible.
- Never create a YouTube account or channel. That is the user's action, always.
- Do not contact, email, or message any podcast, rights holder, or third party.
- `mixfix/` core must not gain any assembly-specific code. The mode registers itself from
  its own folder, the way `split/` does.
- Operator mode only for any selection work — you are the intelligence layer. No LLM API
  calls from inside the engine.

---

## Environment & Constraints

- **Machine:** Windows 11, PowerShell primary, Bash also available. CPU-only — no usable
  NVIDIA driver. faster-whisper must run CPU/int8, model `small` or `medium`, never `large`.
- **ffmpeg is the top landmine.** The first `ffmpeg` on PATH is ImageMagick's bundled
  **4.2.3 from 2020** (`C:\Program Files\ImageMagick-7.1.1-Q16-HDRI\ffmpeg`). It resolves
  concat-list entries against the *working directory* while modern builds resolve them
  against the *concat file's* directory — so concat renders pass or fail depending on cwd,
  and the traceback never mentions it. It also hangs on keyframe recode for section cuts.
  Always use `mixfix.tools.FFMPEG` / `FFPROBE`, which prefer `FFMPEG_BIN`, then the WinGet
  Gyan build. Never call a bare `ffmpeg`.
- **yt-dlp** on this machine, all four load-bearing (see
  `clipinn/lessons/ytdlp-download-port-2026-07.md`): one cookie source
  `--cookies-from-browser firefox` (never a browser ladder — Chrome/Edge DBs can't be copied
  while running and raise DPAPI errors); no `--extractor-args`; never a bare `/b` in the
  format selector (it can silently resolve to audio-only and still exit 0); force H.264 with
  `[vcodec^=avc1]`. Transient failures get bounded exponential backoff, not a different
  cookie source.
- **yt-dlp empty output is a transport failure, not a finding.** SSL `UNEXPECTED_EOF` under
  sustained querying exits 0 having printed nothing. Never cache or act on an empty result.
- **State:** SQLite at `mixfix-engine/mixfix.db`, existing schema. Stages are idempotent and
  resumable — rerunning the same `run` command continues from the first non-done stage.
- **No Telegram gate exists in the Channel Workspace.** All stop points are in-session.
- **Analytics:** `channel/workspace/integrations/youtube/` (`py pull.py <slug>`) writes into
  `channels/<slug>/analytics/analytics-log.csv`. OAuth refresh tokens in Testing-mode
  projects expire in about 7 days; if a pull fails on auth, report it rather than working
  around it.

---

## Reuse — Do Not Rebuild

**MixFix engine** (`C:\Users\ALLTRON\content\creathor\mixfix-engine`)

- `mixfix/modes.py` — the mode registry. **REUSE AS-IS.** `register(mode, stages, render_fn, knobs)`.
- `split/` — the reference implementation of a format living outside the core. **READ AS THE
  TEMPLATE**, do not modify.
- `lessons/adding-a-mode.md` — the documented procedure for exactly this task, including both
  traps. **READ FIRST.**
- `mixfix/research.py` — `transcript(video_id, url)` returns auto-captions as
  `[{text,start_ms,end_ms}]`; `fetch_segment(url, start_ms, end_ms)` and `extract_section`
  download only a window; `cut_section(src, out, start_ms, end_ms)` cuts locally. **REUSE AS-IS.**
- `mixfix/assemble.py` — `render_fix` plays a video, replaces the picture for planned
  windows, and stream-copies the original audio. **REUSE AS-IS** — it is registered directly
  as the mode's renderer. The mode has no renderer of its own; an earlier plan for one was
  dropped once it was clear render_fix already does exactly this.
- `mixfix/pipeline.py` — `stage_timing_map`, `stage_fix_shots`, `stage_research_extract`,
  `stage_generate_visuals`, `stage_timeline`, `stage_assemble`, `stage_render_qa`,
  `stage_export`. **REUSE AS-IS** — the mode's back half is FIX's stage list unchanged.
  NOT `stage_fix_intake`: it ingests a whole upload, which is the one thing this mode
  replaces.
- `mixfix/tools.py` — `FFMPEG`, `FFPROBE`, correctly resolved. **REUSE AS-IS.**
- `mixfix/state.py` — the `runs.mode` CHECK constraint has been REMOVED, and the migration
  generalised to rebuild any legacy database that still carries one. The registry rejects
  unknown modes well before the DB would. **Nothing to do for a future mode.**

**Channel Workspace** (`C:\Users\ALLTRON\channel`)

- `workspace/playbooks/onboarding.md` — new-channel flow. **REUSE AS-IS.**
- `channels/_TEMPLATE/` — project skeleton. **COPY.**
- `workspace/playbooks/title-caption.md`, `seo-workflow.md`, `pre-publish-review.md`,
  `publishing.md` — **REUSE AS-IS.**
- `workspace/knowledge/00-index.md` — load before any packaging, policy or monetization work.
- `workspace/registry/engines.md` + `engines.json` — **EXTEND** with the new mode.

**Skills:** `clip-scoring` (the selection rubric), `timing-map` (the canonical schema),
`thumbnail-lab`, `render-qa`, `publish`. Use them rather than reinventing their logic.

**Research of record** (read-only, in `idea-lab/`): `idea-bank/multi-podcast-longform-clips.md`,
`idea-bank/comedy-source-scorecard.md`, `idea-bank/longform-clips-pilot-spec.md`,
`audits/story-podcast-longform-2026/FINDINGS.md`.

---

## Architecture Summary

The channel publishes themed assemblies. Each video is built from **one source episode**:
several segments selected against a single promise, joined into one 16:9 file. The channel
spans multiple podcasts; an individual video does not. This matches every working exemplar
measured (Comedy Burst, Charo Comedy Clips, Raymonday, Pody Pod) and keeps v1 scope small.
Multi-episode assembly is a later knob, not part of this build.

The engine work is a new MixFix mode, `assembly`, in its own top-level folder that registers
itself into the core on import — the same shape as `split/`. Per `lessons/adding-a-mode.md`,
a new mode is a stage list plus one plan stage, not a new pipeline:

```
fix_intake → timing_map → assembly_plan → research_extract → timeline → assemble → render_qa → export
   reuse        reuse          NEW             reuse           reuse    new branch    reuse     reuse
```

The load-bearing constraint: `stage_assembly_plan`'s result must match the existing
`replace_plan` contract (`scenes[] {id, segment_ids, visual_intent, queries}`). SPLIT got
`research_extract`, the timeline builder and the review board for free by matching that
shape. Match the contract and the downstream is free; diverge from it and this becomes a
rewrite.

Selection runs in operator mode: the pipeline pauses and writes a task file, the agent scores
candidate windows against the clip-scoring rubric and the video's promise, writes the result
back, and the run resumes.

---

## Decisions

### Resolved

- Format is the themed assembly, 15–25 min, several segments to one promise. Not raw excerpts.
- The raw-excerpt control arm is **dropped**. Eight assembly channels across 697 videos run a
  292,000 median-of-medians against one raw-excerpt channel at 5,800 — a 50x gap that five
  videos could neither resolve nor overturn.
- Sources are **Theo Von, TigerBelly, Kill Tony** — 2,925 lightly-harvested hours between them.
- Subject is comedy with a topical wrapper. **Not** tech, AI, business, or finance: zero
  breakouts in 124 long-form channels and 240 short-form ones.
- Pilot is 9 videos, 3 per source, rotating publish order T/B/K/T/B/K/T/B/K.
- The decider is **average view percentage**, not views. CTR second, views directional only.
- Rights posture: proceed on observed incumbent tolerance. Any copyright strike or
  reused-content/inauthentic flag is an immediate full stop.
- Engine placement: a new MixFix mode folder, not Clipinn and not a fork.
- Each video draws from one source episode; the channel spans sources.
- Monetization is out of scope for the pilot. Do not enable or apply for it.

### Delegated to agent

- Channel name and handle: propose **three** at the Phase 1 stop point. Criteria —
  source-agnostic so podcasts can be added or dropped without the name fighting it;
  searchable; must not impersonate or imply endorsement by any show or comedian.
- Stage and schema field naming inside the new mode: match existing MixFix conventions.
- Which specific episodes to draw the nine assemblies from: pick for topical substance and
  self-contained stories; prefer episodes not already covered by the incumbent clippers named
  in `comedy-source-scorecard.md`.
- Thumbnail production route: agent's choice between `thumbnail-lab` and a scripted
  composite — prefer whichever needs less new code.

### BLOCKING — resolve before build

None. One **human action** gates Phase 2: the user must create the YouTube channel themselves
once a name is chosen at the Phase 1 stop point.

---

## Phases

### Phase 1 — Channel project exists

**Outcome:** A Channel Workspace project for the new channel, populated from the template,
with a profile and research profile reflecting the decisions above, and the channel registered.
Three candidate names proposed against the stated criteria.

**Reuse:** `workspace/playbooks/onboarding.md`, `channels/_TEMPLATE/`, `workspace/knowledge/`.

**Verification (all must pass, each checkable against a tool result):**
- `channels/<slug>/` exists with `profile.md` and `strategy/research-profile.md` non-empty and
  naming the three sources and the assembly format.
- The channel appears in `workspace/registry/channels.md` and `workspace.json`.
- `channels/<slug>/docs/decisions.md` records the resolved decisions from this document.

**STOP:** Report the three proposed names and wait. The user picks one and creates the YouTube
channel. Do not proceed until they confirm the channel exists.

### Phase 2 — `assembly` mode produces one real video (xhigh)

**Outcome:** MixFix has an `assembly` mode in its own folder. Given one podcast URL and a
theme, it selects windows in operator mode, downloads only those windows, joins them behind a
hook lifted from inside the section, plans 4-10 cutaways over the body, and passes the
existing QA gate. One real episode has been run end to end.

**STATUS 2026-08-26 — code built, NOT yet proven.** 34 mode tests, 189 in the suite, core
clean. `assembly_intake` and `assembly_plan` have both run against a real Kill Tony episode.
`assembly_extract` has never completed: YouTube is throttling this machine (a metadata call
that takes seconds took 98-124s, equally on an unrelated video), which is self-inflicted by
debugging volume and decays on its own. **No video has come out of the mode.** Everything
downstream of extraction is written and unit-tested but unexercised against real files.
Resume with `py -m assembly run --project tt-shane-gillis-478` once the link is healthy —
the run is resumable and picks up at extract.

**Before assuming a stall is a bug:** `yt-dlp --simulate --print "%(duration)s"` on an
UNRELATED video. Slow there means the rate limit, not the code. Four mechanism hypotheses
were investigated and all four were wrong; see
`mixfix-engine/lessons/time-a-metadata-call-before-theorising-about-a-stall.md`.

**Reuse:** `lessons/adding-a-mode.md` first; `split/` as the structural template;
`research.transcript`/`fetch_segment`/`cut_section`; `assemble.render_fix` registered directly
as the renderer; `tools.FFMPEG`; the `clip-scoring` skill for the rubric.

**Known trap:** `_fit()` letterboxes while `_fill()` crops. (The `runs.mode` CHECK constraint
trap is gone — the constraint was removed rather than extended, so mode five needs no
migration.)

**Verification (all must pass, each checkable against a tool result):**
- Existing test suite green — paste the pytest summary line.
- `python -m assembly run --project <name>` completes through `export` on a real Theo Von URL.
- `ffprobe` on the output reports 1920x1080 and a duration within 500ms of the hook plus the
  sum of the selected windows.
- The output opens on the hook, and the same moment recurs later in its natural place.
- `insert_plan` produced 4-10 cutaways, none inside the hook.
- `render_qa` stage reports pass.
- MIX, FIX and SPLIT each still complete a run (fixture mode is acceptable) — paste the results.
- `grep -rln "assembly_plan\|insert_plan" mixfix/` returns nothing, proving the core stayed
  format-agnostic.

**STOP:** Report verified results and wait for approval before Phase 3.

### Phase 3 — Nine packaged videos, nothing published

**Outcome:** Nine finished assemblies exist — three each from Theo Von, TigerBelly and Kill
Tony — each carrying the transformation layer, a subject-first title, a thumbnail, and a
description. None uploaded.

**The transformation layer is mandatory on all nine, not a later addition.** Assembly with
zero editing is verbatim the shape `policy-safety.md` lists as purged, and retention measured
without a hook measures a format that never ships. It is done by EDITING, not writing — an
earlier plan for a written cold open, editorial cards and an annotation pass was withdrawn:

- **A hook**, 8-35s, lifted from INSIDE the selected section and played first, so it plays
  twice. Measured selection rule, held 9 of 9 in the 1,065-Short study: a complete spoken
  sentence carrying a number or a named danger. Never a plan or a pleasantry. It must land
  with zero setup and sit deep enough in the body that the replay is not a stutter.
- **4-10 cutaways** over the body, each `visual_type` video, image or generate. The picture
  changes for a few seconds; the audio is stream-copied throughout. Roughly 3-7% of runtime
  is altered — sparse is the intent, not a shortfall.
- **No cutaway inside the hook.** The cold open plays raw.

Both are produced by the `assembly` mode itself; there is no separate pass. Full rationale
and the rejected alternatives: `idea-bank/longform-clips-pilot-spec.md`.

**Reuse:** the Phase 2 mode, which already produces the hook and the cutaways;
`title-caption.md` then `seo-workflow.md`; `thumbnail-lab`; `pre-publish-review.md`.

**Verification (all must pass, each checkable against a tool result):**
- Nine output files exist; `ffprobe` shows each between 15 and 25 minutes.
- Three files per source — list them grouped by source.
- Every file opens on a hook and carries 4-10 cutaways; report the hook duration and the
  cutaway count and type mix (video/image/generate) per video.
- No two videos drawn from the same source episode.
- Each has a title following subject-first-then-source-after-the-pipe, a thumbnail file, and
  a description.
- `pre-publish-review.md` gates run on all nine, results reported per video including failures.
- Cost per video reported: wall-clock and any measured download volume.

**STOP:** Report all nine with their packaging and wait for approval before any upload.

### Phase 4 — Publishing and measurement wired

**Outcome:** The first video is published under an explicit approval, the rotating publish
order is scheduled or documented for the remaining eight, and the analytics pull writes real
rows for this channel.

**Reuse:** `workspace/playbooks/publishing.md`, `workspace/integrations/youtube/`.

**Verification (all must pass, each checkable against a tool result):**
- Exactly one video published, after an explicit in-session approval naming that video.
- `py pull.py <slug>` completes and `channels/<slug>/analytics/analytics-log.csv` has at least
  one new row for it.
- The remaining eight are queued in `channels/<slug>/publishing/queue.md` in T/B/K rotation.
- The gates from `longform-clips-pilot-spec.md` are recorded in the channel's decisions file
  so a later session applies the right ones: rank on average view percentage, never on views;
  read the 30-second retention point separately so a weak cold open is not misread as a weak
  source; kill the format if all nine land under ~25% AVP; hard stop on any strike or
  reused-content flag.
- The publish rule is recorded too: no two videos from the same source episode, no two
  consecutive from the same source channel, 24h+ apart. Wild Recaps' distribution collapse was
  diagnosed as single-source concentration, with the cliff landing exactly when three clips
  from one source video went up inside 24 hours.

**STOP:** Report and hand back. The multi-week measurement is the user's, not this build's.

---

## Do-Not-Touch

- `mixfix/` core files must not receive assembly-specific logic — one registry line aside.
- `split/`, and the MIX and FIX stage behaviour. Regressions there fail Phase 2.
- Existing rows in any `analytics-log.csv` — append only.
- Existing projects and rows in `mixfix.db` other than the schema migration required for the
  new mode value.
- `C:\Users\ALLTRON\content\creathor\clipinn` — not used by this build. Do not modify it.
- Other channels under `channel/channels/` — `human-is-weird`, `recap-lab`, `system-lab`,
  `warriors-at-war`.
- `idea-lab/` is read-only for this build. Its `decisions.md` and `idea-bank/` are the record
  of why this exists, not working files.
- Any live upload path, absent an explicit per-video approval.

---

## Lessons

Lessons directory: `mixfix-engine/lessons/` for engine lessons,
`channel/channels/<slug>/docs/` for channel lessons. One lesson per file, one-line summary at
top, update in place rather than duplicating. Consult existing lessons before each phase —
`adding-a-mode.md`, `ffmpeg-path-shadowing.md`, `range-fetching-is-a-format-problem.md` and
`render-qa-thresholds.md` are all directly relevant to Phase 2.

---

## Definition of Done

The final report must answer each of these with evidence:

1. Channel project exists, is registered, and its decisions file records the resolved decisions.
2. `assembly` mode runs end to end on a real URL and produces a QA-passing 1920x1080 file whose
   duration matches the selected windows.
3. `grep -rn "assembly" mixfix/` shows the core stayed format-agnostic.
4. MIX, FIX and SPLIT still run — regression results pasted.
5. Nine videos exist, three per source, each 15–25 minutes, each packaged and gate-reviewed.
6. Cost per video is reported honestly, including anything that failed or was retried.
7. Exactly one video is published, under a named approval, with an analytics row to show for it.
8. The remaining eight are queued in rotation, and the pilot's decision gates are recorded.

**Out of scope, remaining with the user:** creating the YouTube channel; the multi-week
retention measurement and the scale/drop/kill call that follows it; any monetization decision;
any contact with rights holders.
