# Going Concern — Production System v1

**Engine: MixFix MIX. Not a bespoke pipeline.**
Written 2026-08-26 after reviewing the voyager-1 production and the assembly that failed.

---

## 1. What went wrong, plainly

I built a custom FFmpeg assembly instead of using MixFix. That was the error, and it was
avoidable — MixFix MIX is described in its own README as exactly this format:

> topic → narration script → voiceover → Timing Map → scenes → visual plan → auto-sourced
> clips (searched, ranked, vision-verified) → reviewable timeline → render → QA → export

Everything I hand-built, MixFix already does, and does better. Worse, I re-derived by hand
several things the engine already had solved in config:

| I "discovered" | MixFix already had |
|---|---|
| PATH ffmpeg is ImageMagick 4.2.3, must pin Gyan | `ffmpeg_dir:` in config.yaml |
| loudnorm one-pass undershoots | `lessons/render-qa-thresholds.md`, tolerance 3.0 |
| blackdetect false-fails dark cards | same lesson: uncovered cards render 0x303030 |
| freezedetect false-fails slow stills | `max_freeze_s: 12`, "static visuals are a feature" |
| YouTube section throttling | `min_interval_s: 12.0`, documented with measurements |

## 2. Why the assembly felt wrong — measured, not guessed

| | voyager-1 (works) | Juicero assembly (failed) |
|---|---|---|
| Engine | MixFix MIX | bespoke ffmpeg |
| Runtime | 6:42 | 11:34 |
| Scenes | 46 | 29 |
| **Median scene** | **8.2s** | **17.1s** |
| Mean scene | 8.7s | 23.9s |
| Longest scene | 15.5s | **75.0s** |
| Scenes over 30s | **0** | **11** |
| Visual mix | 23 sourced video + 23 generated | 3 archive clips reused + 6 text cards |
| Transitions | 0.4s crossfade | hard cuts everywhere |
| Visuals driven by | `visual_intent` written per scene from narration meaning | script cue markers |
| Voice | one external VO | Piper scratch |

Mapping that to what you said:

- **"scenes cutting into each other"** — I used hard cuts. MixFix ships `transition_s: 0.4`.
- **"no intentional pacing"** — my median scene is 2.1x the proven length, with 11 scenes
  over 30s and one at 75s. voyager-1 has *zero* scenes over 30s.
- **"visuals disconnected from the voiceover"** — mine changed when a *script direction*
  changed. voyager-1 writes a `visual_intent` per scene describing what that idea looks
  like, then sources or generates to that intent.
- **"messy, not engaging"** — three clips stretched across 11 minutes. voyager-1 has 46
  distinct visuals, half of them purpose-generated.
- **"inconsistent presentation"** — my archive carried other people's branding and burned-in
  captions. voyager-1 uses a project-wide `style_lock` so every generated image shares one
  visual language.

## 3. What actually makes voyager-1 work

1. **Judgement goes in at the topic, not the edit.** `input/topic.json` carries `topic`,
   an explicit `angle` ("Awe earned through engineering specifics, never mystical or
   breathless. No aliens, no speculation."), a long pre-written `research` block, and
   `target_length_s`. The engine produces; the human decides what it's about.
2. **One idea per scene, ~8 seconds.** Long enough to land, short enough to move.
3. **Half the visuals are generated, not sourced.** 23 of 46. Where real footage exists,
   source it; where it doesn't, generate rather than stretch something generic.
4. **`style_lock`** — a byte-identical prompt block prepended to every generated image, so
   the episode looks like one piece and the series looks like one channel.
5. **A human approval gate.** The run pauses at `timeline` until the user approves in the
   review board. I never approve that gate myself.
6. **A documented fallback for sourcing failures.** `HANDPICKS.md` records hand-picked
   windows with in/out timecodes and *why the ranker missed it*.

## 4. What carries over from the research — and what does not

**Carries over (topic, hook, packaging):**
- The niche: business/product failure, from the 762-channel audit.
- Title craft: proper noun + number + reversal; name a true claim, withhold the payoff.
- The fact-verification discipline that caught three real errors before they shipped
  (a wrong Keurig figure, an unsupported causation claim, a fabricated $30 ticket price).
- The verified research packs for Juicero, Nikola, Quibi and MoviePass — **these become the
  `research` field of `topic.json` almost verbatim.** That work is not wasted; it was
  always the input the engine wants.

**Does not carry over (format):**
- The "narrator supplies only numbers, footage makes every claim" rule. That was my
  invention, derived from a Shorts finding, and it is what produced 75-second holds on a
  static press.
- "Held longer than is comfortable" as a stylistic instruction.
- Archive-only sourcing with no generated imagery.
- The 13–22 minute target. voyager-1 works at 6:42. Length should follow the story.

## 5. The system, per episode

0. **Pick the subject** using the audited niche and the title formula. Packaging first —
   if the title doesn't earn a click on paper, don't build it.
1. **Verify the facts** against primary sources. This gate stays; it has already paid for
   itself three times.
2. **Write `input/topic.json`** — topic, angle (including what to avoid), the verified
   research block, `target_length_s`.
3. `python -m mixfix.cli run --mode mix --project <name> --brain operator`
4. **Fulfil AI tasks as the operator.** Read `SOURCING.md` before any `select_clip`.
   Never call an LLM API while operating.
5. **Generate the voiceover externally** — one locked house voice, every episode.
6. **Visual plan**: aim for roughly half sourced / half generated. Declare the `style_lock`
   once for the channel and reuse it byte-identically.
7. **Drop generated images** into `imagery/incoming/<scene_id>/`.
8. **Review board** — `python -m mixfix.cli preview --project <name>`. You approve, not me.
9. **Render → QA gate → export.**

## 6. Decisions needed before the next video

- **House voice.** One voice, locked for the series. Fish Audio's free tier accepts no
  `reference_id`, so a locked custom voice needs either paid Fish credit or ElevenLabs
  credit. This blocks step 5.
- **`style_lock`.** The channel's generated-image look, written once. Needs drafting and
  your approval.
- **First subject.** Juicero is fully researched and verified — the cheapest restart.
- **Target length.** voyager-1 is 6:42. I'd start nearer that than the 13-minute script,
  and let the story set it.
