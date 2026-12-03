## Pilot spec — multi-podcast long-form clip channel (Step 3)

Proposal only. The lab does not build this. Channel Workspace owns the channel;
**MixFix `assembly` mode** owns the engine delta.

_Revised 2026-08-26 (second pass). B+D — written cold open, editorial cards, L3
annotation — is WITHDRAWN. The transformation is done by editing, not writing: a
hook lifted from inside the section plus cutaways over the body. Cheaper,
stronger on policy, and already built. Engine routing also corrected: Clipinn was
the first routing and was wrong._

## The change from the original plan

The original Step 3 was 5 raw excerpts vs 5 themed assemblies. Dropped the raw arm.
Observationally the question is already answered: 8 third-party assembly channels across
697 videos run a 292,000 median-of-medians (Joke WRLD 141k/n=567, Comedy Burst 697k/n=28,
Raymonday 1.2M/n=12, Joke Hive 475k/n=12, Charo 204k/n=21, Peepop 380k/n=9, 432Clips
199k/n=12, Pody Pod 26.5k/n=36) against one raw-excerpt channel at 5,800/n=13. A 50x gap.
Confounded across operators and subjects, yes - but not by 50x, and five videos at n=5
cannot resolve what 697 videos already point at.

So the pilot spends all its slots on the unknown that actually gates the next decision:
WHICH SOURCE DO WE SCALE.

## Design

9 videos. 3 per source: Theo Von, TigerBelly, Kill Tony. Format held constant.

Publish rotating T / B / K / T / B / K / T / B / K so channel warm-up drift hits all three
sources equally instead of loading onto whichever went first.

Held constant across all 9 - these are the control, not the variables:
  - themed assembly, 15-25 min, multiple segments cut to one promise
  - subject-first title, source and guests after the pipe
  - two-heads + bordered evidence inset thumbnail
  - the transformation layer below, applied the same way every time

Never publish two videos from the same source episode, never two consecutive videos from
the same source channel, and keep 24h+ between uploads. This is not tidiness: Wild Recaps'
distribution collapse was diagnosed as single-source concentration, with the cliff landing
exactly when three clips from ONE source video went up inside 24 hours.

## The transformation layer — hook + sparse cutaways

Assembly with zero editing is verbatim the shape
`channel/workspace/knowledge/policy-safety.md` lists as purged ("zero-commentary
compilations"), and its register rates compilations of others' clips as Avoid. That gate is
about YPP eligibility rather than termination — two in-house clipping channels have taken no
strike, no claim, no takedown — but it decides whether ads are ever available, and
retrofitting means recutting every video. So it is settled before production.

**The hook.** One moment lifted from INSIDE the selected section and played first, cold, for
8-35 seconds. Then the video starts from its real beginning, so the hook plays twice.
Selection is not taste — it is the measured rule from the 1,065-Short study, which held on
9 of 9 sampled videos: a complete spoken sentence carrying a number or a named danger works;
a plan or a pleasantry does not. It must land with zero setup, must sit at least two minutes
into the body so the replay is not a stutter, and must fall inside a selected window — a
teaser promising something the video does not contain is punished at the moment it resolves.

**The cutaways.** 12-20 per video, scaled to runtime (`inserts_per_min` 0.9, clamped). The picture changes for a few seconds while the
speaker keeps talking; the audio is stream-copied and never touched. Each cutaway is whichever
asset fits: sourced footage, a generated still, or a timed generated sequence. Roughly 10-17% of
runtime is altered — the rest is the source playing straight, which is the point. It should
feel produced, not re-edited.

**Why this replaced the writing plan.** B+D asked for a written cold open, editorial cards
between segments and an annotation pass — 60-90 minutes of composition per video. Editing is
better on every axis: the rule is "visuals must be original, licensed, or transformatively
edited", and replacing the picture is transformative in the literal sense where text over an
untouched clip is thin; the plan is machine-generated and approved at the existing timeline
gate rather than composed; and none of it needed building, because `render_fix` already does
exactly this.

Human time per video is now roughly an hour, and it is review rather than writing: pick the
windows and the hook, approve the cutaway plan.

Honest about what it buys: movement from the explicitly purged shape toward the explicitly
surviving one ("faceless is fine WITH original research, custom scripts, real editing, human
judgment"). At 3-7% altered it is a light touch, and it is a risk reduction, not a clearance.
Only YouTube decides.

## What decides it - and it is not views

Views are algorithm-mediated and ~100x noisy on a cold channel (@jr86vn26's own 13 clips
span 111 to 292,000 on one channel, one format, one period). At n=3 per source, views
cannot separate a good source from a lucky upload. Do not rank sources on views.

  PRIMARY    average view percentage. Content-mediated, stabilises far faster than views,
             and it is the number that says whether the assembly actually holds.
  SECONDARY  CTR, once impressions clear ~1,000 per video.
  TERTIARY   views - directional only, reported but never the decider.

This follows the KOReels finding already in the ledger: nothing measurable predicted views
there either, and the r=-0.56 that looked real collapsed to r=-0.05 once the cherry-picked
extremes came out. Do not repeat that with n=3.

**Read the first 30 seconds separately.** The hook is inside the retention curve, so a weak
hook depresses whole-video AVP and would be misread as a weak source. Pull the 30s retention
point per video and judge the HOOK on that; judge the SOURCE on AVP from the first segment
onward. Two decisions, two numbers. This is also why the pilot ships with the layer rather
than adding it later: a hook changes retention directly, so nine videos measured without one
would measure a format that never ships.

## Gates

  SCALE a source    its 3 videos hold clearly higher AVP than the other two sources'
  DROP a source     consistently lowest AVP across all 3
  KILL the format   all 9 under ~25% AVP - the assemblies do not hold regardless of source
  FIX THE HOOK      30s retention consistently poor while later retention holds - that is
                    the hook failing, not the source
  STOP IMMEDIATELY  any copyright strike, or any reused-content / inauthentic flag.
                    That is a channel-level event, not a video-level one.

## Engine (built and proven)

MixFix `assembly` mode. Shape: **select a section, then FIX it.** The back half of the stage
list is FIX reused unmodified — `render_fix` already plays a video and replaces the picture
for planned windows while stream-copying the audio. What FIX could not do is choose a section,
and that is the only genuinely new code.

  assembly_intake -> assembly_plan -> assembly_extract -> assembly_cut
  -> timing_map -> fix_shots -> insert_plan -> research_extract
  -> generate_visuals -> timeline -> assemble (render_fix) -> render_qa -> export

Per-channel behaviour is `assembly.channel_style` plus `fix.max_cover_s` and
`fix.min_return_gap_s` — a profile, not a fork. Comedy wants fast literal cutaways on
references and punchlines; an informational channel wants slower inserts on claims.

Cutaway count scales with runtime (`assembly.inserts_per_min` 0.9, clamped 12-20), so a
25-min cut carries proportionally more than a 12-min one instead of a flat handful.

**Reference sourcing (the default flow, KB: reference-sourcing-gate-...):**
title -> transcript (exact scenes only; most b-roll has no captions) -> **storyboard-tile
gate** (crop YouTube's scrubber previews, judge subject and gross composition WITHOUT
downloading any window) -> **deep-link the human** (`url&t=`) -> **download only the chosen
winner**. This took the per-candidate window download — the part that hit 245s throttle
timeouts and killed whole scenes — out of the sourcing loop; only the winner is fetched, and
a winner that fails advances instead of failing the scene. The tile gate catches
right-topic/wrong-picture that title+transcript miss (a talking head under the right title, a
burned-in lower-third, a text card). Its limit: 160x90 tiles are a subject filter, not a
fine-detail one, so a thin banner can slip through — which is why the human deep-link check
stays. In autonomous (api) mode with no human, the judge sets a `caution` on any pick a tile
cannot fully clear, and the scene is held (dropped from the render, deep-link recorded) rather
than shipping a banner.

**Generated cutaways** (image / motion) run automatically via the machine's Grok/xAI account
(`gemini_image.py`, grok-imagine-image), no hand-made-image pause. Used where no real footage
exists — declassified subjects, hypotheticals.

Status: **proven end to end, 2026-08-30.** JRE #2531 (179 min) -> export/final.mp4: 940s,
1920x1080, h264/aac, QA all-pass, duration within 40ms of plan. 17 planned cutaways, **12
carried real content** (9 sourced through the storyboard gate + 3 Grok-generated), 81.7%
coverage. Confirmed by frame: the sourced Tower-of-London and Navy-dolphin cutaways and the
generated spy-pigeon sequence all land at their planned second. Rejections were honest and
visual — a CBS lower-third orca, watermark/text-card belugas — and two picks were lost to a
winner-download throttle timeout, not to the gate. Expect ~70-80% cutaway fill on a first
pass over a slow/throttled link, higher on a healthy one. 215 tests green.

## Honest limits

- n=3 per source gives a directional read, not a statistical one. This pilot's real payload
  is operational: can we produce these, at what cost per video, and does anything get
  flagged. Treat the source ranking as a lead to follow, not a finding.
- **The exemplars' own transformation level is UNVERIFIED.** Joke WRLD, Comedy Burst, Charo,
  Raymonday and Pody Pod were measured on titles, durations and view counts only — none has
  been watched. Whether they run intros, cards or annotation is unknown, and if they do the
  B+D cost estimate is calibrated against nothing. Watch two of them (`watch.py`) before
  committing production time; it is the cheapest open check on this page.
- Cadence and channel age of the incumbents are still unmeasured (flat listings carry no
  timestamp), so "how fast did Pody Pod get to 26.5k" is unknown and cannot inform pacing.
- Rights posture is inferred from incumbent survival, never confirmed.
- Per-video wall-clock cost is still throttle-dominated, not engine-dominated. The
  storyboard gate made SOURCING cheap (no window downloads — one ~200KB board per candidate),
  so the remaining cost is the winner fetches: one 15-25 min source pull plus one download per
  accepted cutaway. On a throttled link those winner fetches are where the minutes and the
  occasional lost cutaway go; on a healthy link this should be well under an hour. Whisper on
  the cut is CPU-bound but unattended.
- The engine has never produced a video. Everything downstream of extraction is written and
  unit-tested but unexercised against real files.
