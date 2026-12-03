# Competitive Shorts Intelligence — @recapedlab vs 6 outdoor Shorts channels

Research date: 2026-08-10 · Method: `yt-dlp` metadata sweep (1,065 Shorts across 7 channels) +
`idea-lab/watch.py` frame/cut measurement on 10 videos (5 hits, 2 flops, 2 of ours, 1 mid) +
frame-by-frame visual read + silence/loudness probe + web verification of the source channel.

---

## 0. EXECUTIVE SUMMARY

**The single biggest finding is not about editing. All six "competitors" are clip channels
repackaging the same source: Outdoor Boys (Luke Nichols, 20.3M subs, 436 long-form videos,
retired May 2025).** So are you. You are not in a content niche — you are in a *clipping race
over one finite archive*, against six others, for an audience of 20.3M people whose favourite
creator stopped uploading.

Proof (yt-dlp descriptions and titles, verbatim):

| Channel | Attribution evidence |
|---|---|
| WildDen | description on 32M hit: `Credit - @OutdoorBoys` |
| AdvntrNest | description on 73M hit: `Credit - @OutdoorBoys` |
| Adventuring Coast | description on 5.6M hit: `Credit - @OutdoorBoys` |
| Outdoorbruvs | `Credit: @Outdoorboys`, titles name **Luke, Tommy, Nathan** (his family) |
| Camping Bros | `@OutdoorBoys` typed **inside 90% of titles** |
| Outdoor Ember | `#outdoorboys` on **every** title; has diversified to other sources (`credits: @outdoortom9675`) |
| **recapedlab (Wild Recaps)** | `#OutdoorBoys` in your own descriptions |

The same *source moments* appear on 3–4 channels each: the $200–$800 Alaska steak, the seaweed
weapon, the sleeping-on-fire night, the dead walrus, the cow-horn mug, the alligator hunt with
his son. You are all cutting the same 436 videos.

**Every one of them has zero long-form uploads.** `yt-dlp` returns
`This channel does not have a videos tab` for all six. Pure Shorts farms.

### What actually separates them from you

Three measured differences, in order of size:

1. **Duration.** Their last 30 uploads: median 29–56s, and **five of six have literally never
   exceeded 60 seconds**. Your last 28: median 118s, 23 of 28 over 60s, up to 176s.
2. **What moment gets cut.** Their hits open *inside a peril or a discovery*. Their flops open on
   *setup or process*. Your last five uploads are all process (charcoal kiln, knife-making, burnt
   potato, bait, lost sleeping pad) — the exact category that flops on every one of their channels too.
3. **Frame economy.** Their hits punch in full-bleed on a face at t=0 (or slap a persistent hook
   title in the top bar). Yours letterboxes a 16:9 crop into blurred bars, so your subject is ~40%
   of the screen and your captions land in dead space.

### What is NOT the problem

- **Not the automation.** On 2026-08-05 your system uploaded three Shorts: **8,162 / 249 / 40 views.**
  On 2026-08-01: **46,357 / 659 / 98.** Same day, same pipeline, 200–473× spread. A broken uploader
  or a throttled channel cannot produce a 46k video.
- **Not audio.** `silencedetect` at −45 dB / 0.4 s found **zero silence gaps in all eight sampled
  files**, yours and theirs alike. You all run a continuous bed. No difference.
- **Not upload volume.** You upload 1.2 Shorts/day. WildDen 0.54, Outdoor Ember 0.81. You out-publish
  the active competitors.
- **Not "people dislike it."** Your like-rate is *higher* than theirs (3.6% median vs 1.9–2.4%).
  That is diagnostic, and not in the way it looks — see §17.

---

## 1. THE DATA

### 1.1 Whole-channel view distribution (every Short on each channel)

| Channel | Subs | Shorts | Total views | Median | p10 | p90 | Max | Min | Top-10% share |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AdvntrNest | 405,000 | 282 | 649,930,000 | 333,000 | 74,000 | 6,800,000 | 73,000,000 | 21,000 | 65.7% |
| WildDen | 205,000 | 179 | 261,946,900 | 122,000 | 42,000 | 3,100,000 | 32,000,000 | 3,900 | 83.8% |
| Camping Bros | 125,000 | 90 | 113,875,000 | 126,000 | 48,000 | 609,000 | 84,000,000 | 17,000 | 90.5% |
| Outdoorbruvs | 56,300 | 162 | 83,532,700 | 43,000 | 24,000 | 264,000 | 54,000,000 | 1,600 | 90.3% |
| Outdoor Ember | 39,600 | 258 | 71,859,900 | 54,000 | 27,000 | 615,000 | 5,100,000 | 8,700 | 68.5% |
| Adventuring Coast | 4,320 | 67 | 7,538,329 | 30,000 | 1,400 | 50,000 | 5,600,000 | 829 | 79.8% |
| **recapedlab** | **99** | **28** | **99,636** | **604** | **25** | **11,000** | **46,000** | **13** | **62.2%** |

Read this correctly. **Adventuring Coast is the honest comparison** — 4,320 subs, median 30,000
views, 7× more views per subscriber than the 405k channel. Subscriber count is not the moat.
Their *floor* scales with subs (405k subs → min 21,000; 4,320 subs → min 829), but their *median*
does not. A 4k-sub channel in this niche runs a 30,000 median. You run 604.

The gap is not 99-vs-405,000 subscribers. The gap is 604-vs-30,000 at comparable size.

### 1.2 Last 30 uploads — the operating system

| Channel | n | Median dur | Min | Max | **>60s** | Median views | Like% | Days/upload | Last upload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Outdoor Ember | 30 | **29s** | 17 | 41 | **0** | 55,280 | 2.15 | 1.24 | 2026-08-09 |
| AdvntrNest | 30 | **43s** | 28 | 58 | **0** | 103,695 | 1.90 | 1.97 | 2026-07-10 |
| Outdoorbruvs | 30 | **48s** | 31 | 59 | **0** | 76,688 | n/a | 1.00 | 2026-06-05 |
| WildDen | 30 | **54s** | 14 | 60 | **0** | 140,218 | 2.40 | 1.86 | 2026-08-09 |
| Adventuring Coast | 30 | **56s** | 15 | 60 | **0** | 31,484 | 4.76 | 1.21 | 2026-07-19 |
| Camping Bros | 30 | 138s | 59 | 180 | 26 | 100,987 | 2.09 | 7.48 | 2026-07-04 |
| **recapedlab** | 28 | **118s** | 14 | 176 | **23** | **604** | 3.59 | 0.81 | 2026-08-09 |

**The 60-second ceiling is the most consistent pattern in this entire dataset.** 150 consecutive
uploads across five channels, not one over 60 seconds. That is not coincidence; that is a rule
those operators are following.

Camping Bros is the exception that teaches the rule — see §4.3.

### 1.3 View velocity (views/day since upload, median)

| Channel | ≤60s Shorts | >60s Shorts |
|---|---:|---:|
| WildDen | **5,177** | — |
| Outdoor Ember | **4,458** | — |
| AdvntrNest | 1,657 | — |
| Outdoorbruvs | 963 | — |
| Adventuring Coast | 722 | — |
| Camping Bros | 422 (n=4) | 705 (n=26) |
| **recapedlab** | **37** (n=5) | **45** (n=23) |

**Honest caveat, and it matters:** *within your own channel*, duration does **not** predict
performance. Your ≤60s band is your *worst* band (37 v/day, n=5), your 61–110s band is your best
(99 v/day, n=8). Your five short ones are also your five weakest topics ("The Hand Test", 14s,
119 views). So duration is confounded with topic in your data and cannot be causally separated
from public information. **Treat "cut to ≤60s" as the highest-priority hypothesis to test, not as
a proven fix.** Experiment A in §16 is designed exactly to break that confound.

### 1.4 Measured video craft (`watch.py`, 10 videos)

| Video | Views | Dur | Cuts | Cuts/s | 1st cut | Median shot |
|---|---:|---:|---:|---:|---:|---:|
| WildDen — luxury steak | 32M | 55.8s | 20 | 0.36 | 4.5s | 2.17s |
| AdvntrNest — dead walrus | 73M | 59.6s | 22 | 0.37 | 3.8s | 1.87s |
| Outdoorbruvs — rain boots | 54M | 49.4s | 14 | 0.28 | **14.5s** | 2.33s |
| Camping Bros — −40° | 84M | 60.0s | 7 | 0.12 | 4.5s | 6.85s |
| Outdoor Ember — WWII bomber | 5.1M | 22.6s | 8 | 0.35 | 3.5s | 2.30s |
| Adventuring Coast — dropped breakfast | 5.6M | 33.1s | 6 | 0.18 | 2.8s | 1.97s |
| Adventuring Coast — country-fried steak | 829 | 49.2s | 19 | 0.39 | 8.2s | 1.68s |
| WildDen — storm | 3,900 | 38.8s | 11 | 0.28 | 0.9s | 2.08s |
| **recapedlab — car died** | **46k** | **102.3s** | 20 | 0.20 | 2.3s | **3.80s** |
| **recapedlab — lost pad** | **13** | **127.4s** | 21 | 0.16 | 1.5s | **4.52s** |

**Cut rate does not separate hits from flops.** The 829-view flop has the *highest* cut rate in the
set (0.39/s) — higher than the 32M and 73M hits. The 84M hit has the *lowest* (0.12/s, 6.85s median
shot). Anyone telling you "cut faster" is guessing. What *does* separate them is what §3 covers.

Your median shot (3.8–4.5s) is 2× theirs (1.87–2.33s), but Camping Bros' 84M video sits at 6.85s.
Pacing is a second-order lever here, not the lever.

---

## 2. COMPETITOR BREAKDOWN

### 2.1 WildDen — 205k subs · 179 Shorts · 262M views · **still active, daily**

**Positioning.** Alaska survival, cold, and food-as-luxury-in-extremis. Almost every top title
contains a temperature, a dollar figure, or the word *survive*.

**Content pillars** (from the 179-title corpus): (1) expensive meal cooked in brutal cold —
"$800 steak", "$600 tomahawk", "$400 lamb"; (2) shelter under threat — snow cave, buried 3m,
ice shelter; (3) animal peril — wolves, bear, mice; (4) discovery — WWII bunker, secret cabin.

**Title formula.** Third-person or first-person subject + extreme condition + survival verb.
`I Cooked A Luxury Steak While Lost In The Freezing Alaska Wilderness`.
Long titles (10–15 words), no emoji, no hashtags. Description is literally `Credit - @OutdoorBoys`
and nothing else. **No tags.** Packaging effort is entirely in the title.

**Visual identity.** Full-bleed 9:16 punch-in crop — the 16:9 source is zoomed so the face fills
the frame edge to edge. **No blur bars, no letterbox, no wasted pixels.** Captions are small,
all-caps, white with a heavy black stroke, centred at ~48% frame height, 2–3 words per card.
Deliberately unobtrusive — the face is the content, the caption is a subtitle.

**Frame 0 of the 32M hit:** face fills frame, mouth open mid-word, hand raised in a counting
gesture. **Frame 0 of the 3.9k flop:** a bike trailer wheel sitting in mud. No face, no person,
no stakes. That is the whole difference between 32,000,000 and 3,900.

**Why they win:** highest view velocity in the set (5,177/day), sharpest title discipline,
strictest 60s ceiling, daily cadence. This is the model to copy.

### 2.2 AdvntrNest — 405k subs · 282 Shorts · **650M views** — the volume leader (stopped 2026-07-10)

**Positioning.** Identical library to WildDen — same steak, same seaweed, same walrus — but
broader: jungle, US Army training, pythons, iguanas, octopus. Clips multiple sources.

**The most important number on this channel: 282 Shorts, minimum 21,000 views, zero under 5k.**
At 405k subs the subscriber base guarantees a floor. That floor is *earned*, not given — it is what
a 650M-view channel's warm audience looks like. Do not read it as "everything they post works."

**Title formula.** `Man/He + [verb] + [extreme condition]`, 6–10 words, frequent emoji clusters
(🥶🔪 😱🔥 🍍❄️), heavy caps for emphasis: `Man COLLAPSED In Alaska, Forced To Burn FUEL ADDITIVE 🔥`,
`SNOW SWALLOWED HIM ALIVE`. Description: `Credit - @OutdoorBoys`. No tags.

**Visual identity.** Full-bleed punch-in like WildDen. One-word all-caps captions mid-frame.
**Channel-specific device: added meme VFX** — at 14.0s in the 73M walrus video, glowing orange eyes
are composited onto the subject. That is an edit-added stylization no other channel in this set uses.

**Their bottom 8 are all cooking-process clips** (octopus, crab, "Most Insane Way To Cook Fish").
Same lesson as everywhere: *process floors, peril ceilings.*

### 2.3 Camping Bros — 125k subs · 90 Shorts · 114M views · **the format outlier** (stopped 2026-07-04)

**The only competitor that runs long Shorts and wins:** median 138s, 26 of 30 over 60s, up to 180s,
median views 100,987, top video 84M.

**Why it works, and it is not the length — it is the persistent hook card.** Every frame of the 84M
video carries a two-line title burned into the top blur bar:

> **Camping in -40 degrees** <span style="color:orange">**almost froze to death**</span>

White text, the payoff phrase in orange, up for all 60 seconds. Anyone who lands on this video at
second 38 immediately knows the premise and the promised payoff. That card is doing the work that
a 25-second runtime does elsewhere: it makes a mid-video arrival legible.

Measured craft: **7 cuts in 60s, 0.12 cuts/sec, 6.85s median shot** — the slowest video in the
entire sample, and the biggest.

**Title formula.** Lowercase, conversational, always names the source: `Camping in -40 degrees
almost froze to death (@OutdoorBoys)`. The `@OutdoorBoys` mention is *inside the title* on ~90% of
uploads — an explicit search/recommendation hook for the 20.3M orphaned audience.

**This is the closest existing proof that your long format can work — but only with their overlay
discipline.** See §14, Track B.

### 2.4 Outdoorbruvs — 56.3k subs · 162 Shorts · 83.5M views (stopped 2026-06-05)

**The most *transformative* channel in the set, and the only one investing in metadata.**

- Titles use the **family's first names**: `Nathan Wore Rain Boots in 10 Degree Weather and Luke Had
  to Save Him 🥶`, `Tommy Asked His Dad For Help Building a Survival Shelter in the Rain 🪵`. This
  presumes and rewards audience familiarity — it is written for Outdoor Boys fans, not cold traffic.
- **Full 60-word written description** summarising the whole clip, plus **28 keyword tags**
  (`outdoor boys`, `Luke outdoor boys`, `Alaska wilderness`, `bushcraft`, `extreme cold survival`…).
  The only channel in the set doing this.
- **Added-value explainer overlay.** At 47.8s of the 54M video, a four-line factual block sits
  across the bottom: *"RAIN BOOTS TRAP MOISTURE AND HAVE ZERO INSULATION IN SUB-ZERO TEMPS. THAT
  COMBINATION PULLS HEAT AWAY FROM YOUR FEET FASTER THAN BARE SKIN WOULD."* This is genuine
  transformation — commentary the source video does not contain.

**Structure (measured):** first cut at **14.47s**. The opening 14 seconds is one unbroken talking-head
shot in which Luke narrates the *entire premise, problem and reveal* — "Poor Nathan… he's not wearing
his boots, he's wearing his rain boots. And it's [10 degrees]." Then 14 cuts in the remaining 35s
resolve it. **Long verbal hook → fast visual payoff.** Distinct from everyone else's fast-from-zero.

### 2.5 Outdoor Ember — 39.6k subs · 258 Shorts · 71.9M views · **still active, daily** · shortest format

**The most systematised channel in the set, and the one whose system is easiest to copy.**

Median duration **29s** — half of WildDen. Range 17–41s. Never over 41s in the last 30.

**Five named title templates**, used across 258 uploads:

| Template | Example |
|---|---|
| `He [verb]ed [X]… And It Actually Worked 😳🔥` | *He Lit a Campfire with a Gasoline Trail… And It Actually Worked* |
| `This Might Be the [superlative] [X] Ever [Made/Attempted] 😳` | *This Might Be the Craziest Beach Fossil Hunt Ever Attempted* |
| `The Easiest Way to [X] 😳` | *The Easiest Way to Filter Wild Water While Camping* |
| `The Ultimate [X] 😳🔥` | *The Ultimate Battle with a Giant European Wels Catfish* |
| `From [A] to [B] 😳` | *From a Raw Stone to a Sharp Homemade Survival Tool* |

Every title ends `#shorts #outdoorboys`. Every title carries 😳 plus a topic emoji.

**Frame 0 of the 5.1M hit: a red curved arrow drawn onto the water, pointing at the wreck**, with
the caption `WATER`. Annotation *before* the reveal.

**They have outgrown the source.** Recent uploads include Spanish paella, Italian gelato, European
catfish, an excavator crushing a car — credited to `@outdoortom9675` and others. They kept
`#outdoorboys` as a discovery tag while migrating off the dependency. **This is the survival path
for a clip channel and you should note it.**

### 2.6 Adventuring Coast — 4,320 subs · 67 Shorts · 7.5M views (stopped 2026-07-19)

**The single most useful channel for you, because it is nearly your size.**

Median 30,000 views on 4,320 subs. Their recent-30 median is 31,484 with a *floor* around 18,000 —
at roughly 43× your subscriber count they get 50× your median. Views scale with subs here, but
their per-video median at small size is 30k, not 604.

**One 5.6M outlier**, second-best 169,000 — a 33× gap. Their normal is ~30k; do not model on the outlier.

**Packaging (heaviest text treatment in the set).** The 5.6M video runs **three simultaneous text
layers**: (1) a persistent bottom title card `THE BIGGEST FAIL OF A BREAKFAST` in yellow with red
outline; (2) karaoke captions mid-frame; (3) **a red arrow annotation pointing at the dropped food
at t=0**. Frame 0 *is* the accident, annotated.

**Titles.** `He/Man + [action] + emoji`, 6–10 words, emoji at the end or start. Misspellings
throughout (`He Fialed`, `Deserted Iskand`, `Maling Camping Oatmeal`) — and it does not appear to
hurt them, which is evidence about what YouTube actually reads.

**Their flops are dark.** Frame 0 of the 829-view video is a night shot inside a tent, face in
shadow, low contrast. Frame 0 of the 5.6M is bright daylight + red arrow + fail label.

---

## 3. HOOK ANALYSIS — first 1–3 seconds

Measured from `watch.py` `hook_words` (auto-caption transcript of the opening) and frame 0.

### 3.1 What is said at t=0

| Video | Views | Opening words |
|---|---:|---|
| WildDen steak | 32M | *"I don't mind being cold. I don't mind sleeping on the ground, and I don't mind being hungry. But I only do one of those things at a time. So tonight I'm eating like a king."* |
| AdvntrNest walrus | 73M | *"I don't know what killed this walrus, but those tusks look old."* |
| Outdoorbruvs boots | 54M | *"Poor Nathan, we get out here and starts complaining about his feet being cold. I'm like, 'Why? You have a pair of −60 boots.' I look over and he's not wearing his boots, he's wearing his rain boots."* |
| Outdoor Ember bomber | 5.1M | *"You can see right here in the water there's an engine. Yeah, see it? That's the propeller and the engine and the wing."* |
| Camping Bros −40° | 84M | *"It's −20. You got to eat your food quick, otherwise it's going to be cold."* |
| Adventuring Coast breakfast | 5.6M | *"Breakfast, we've got leftover scrapple."* → **drops it at ~4s** |
| **recapedlab car** | **46k** | *"That's not good. Uh, our car doesn't want to start and it sounds like it's the battery. It's 0°F right now."* |
| Adventuring Coast steak | **829** | *"I think it's time to start making dinner. I was thinking country-fried steak sounds really good."* |
| **recapedlab lost pad** | **13** | *"stew right there. Yes, I will take some of that. Oh, that's good. All that melted bacon fat…"* |

**The rule, and it holds across all nine:**

> **Hits open inside a complete, self-contained statement that contains a stake or an anomaly.
> Flops open on a setup, a plan, or an ambient pleasantry.**

- 32M: a complete rhetorical structure ending in a promise ("tonight I'm eating like a king").
- 73M: an anomaly with an open question ("I don't know what killed this walrus").
- 54M: an entire mini-story with a reveal, in one breath.
- 5.1M: a discovery in progress ("there's an engine… that's a B-24").
- **829: a plan** ("I think it's time to start making dinner").
- **13: a pleasantry** ("Oh, that's good. All that melted bacon fat…").

Your 46k video obeys the rule ("That's not good… car doesn't want to start… 0°F"). Your 13-view
video breaks it completely. **This is the highest-signal, lowest-cost thing you can change.**

### 3.2 What is on screen at t=0

| Video | Views | Frame 0 |
|---|---:|---|
| WildDen steak | 32M | Face fills frame, mouth open, hand mid-gesture. Full-bleed. |
| AdvntrNest walrus | 73M | Extreme punch-in on face, sunglasses, mouth open. Full-bleed. |
| Adventuring Coast | 5.6M | The food being dropped + **red arrow** + persistent fail-title. |
| Outdoor Ember | 5.1M | Bright green water + **red curved arrow** + caption `WATER`. |
| Camping Bros | 84M | Man eating in the dark, but **persistent orange/white title card on top**. |
| Outdoorbruvs | 54M | Child in a blue snowsuit in a tent, full-bleed, caption `LIKE`. |
| WildDen flop | 3,900 | **A bike wheel in mud. No person.** |
| Adventuring Coast flop | 829 | **Dark tent, face in shadow, low contrast.** |
| **recapedlab 46k** | 46k | Small letterboxed face in blur bars, caption `Fahrenheit`. |
| **recapedlab 13** | 13 | **Dark night shot, man eating from a mug, letterboxed, yellow 3-item title.** |

**Rules extracted:**
1. A **human face, large, mid-expression** at t=0 → every full-bleed hit has one.
2. If no face, then **the anomalous object annotated with a red arrow** (2 of 6 hits).
3. If neither, then **a persistent burned-in hook title** carries it (Camping Bros, 84M).
4. **Gear, terrain, and darkness at t=0 are the flop signature** — both flops, and both of yours.

### 3.3 Hook formulas actually observed (no invented ones)

| # | Formula | Evidence |
|---|---|---|
| H1 | **Contrast-then-promise** — "I don't mind X, Y or Z. But I only do one at a time. Tonight I'm eating like a king." | WildDen 32M |
| H2 | **Anomaly + open question** — "I don't know what killed this walrus, but…" | AdvntrNest 73M |
| H3 | **Whole story in one breath, reveal at the end of the sentence** — "…he's wearing his rain boots." | Outdoorbruvs 54M |
| H4 | **Discovery in progress** — "You can see right here in the water there's an engine." | Outdoor Ember 5.1M |
| H5 | **Number as the first word** — "It's −20." / "It's 0°F right now." | Camping Bros 84M, your 46k |
| H6 | **Accident as frame 0**, annotated, no verbal setup | Adventuring Coast 5.6M |
| H7 | **Persistent title card states the peril** while the video starts calm | Camping Bros 84M |

None of these is "This is what happens when…" or "Watch what happens…". **Nobody in this niche uses
manufactured curiosity phrasing.** The hook is always a real sentence the subject actually said,
selected because it is complete and contains a stake.

---

## 4. EDITING ANALYSIS

### 4.1 The measured facts

- Cut rate range across hits: **0.12 – 0.37 cuts/sec**. Across flops: **0.28 – 0.39**.
  **Overlapping ranges. Cut rate does not predict performance in this niche.**
- Median shot across hits: 1.87–6.85s. No convergence.
- First cut across hits: 2.8s – 14.5s. No convergence.
- **No speed ramps, no slow-motion, no transitions, no zoom effects observed in any sampled hit.**
  Cuts are hard cuts. The only added effects seen anywhere: AdvntrNest's glowing-eyes meme VFX and
  the red arrows on Adventuring Coast / Outdoor Ember.
- **No added voiceover on any channel.** Every hook is the source subject's own audio.
- **No silence anywhere.** `silencedetect −45 dB / 0.4 s`: zero gaps in all 8 files including yours.

### 4.2 The structures that actually recur

**Structure A — Punch-in Talker (WildDen, AdvntrNest; 32M and 73M)**
```
0.0–4.0s   Full-bleed face, mid-sentence, complete claim. No cut.
4.0–~20s   0.35 cuts/sec between talking head and what he's describing.
~20–45s    Escalation: the thing gets built / cooked / examined. Same rate.
~45–56s    Payoff shot (the meal, the object) — usually on the face reacting.
End        Hard stop, mid-flow. No outro, no CTA, no logo.
```

**Structure B — Long Verbal Hook (Outdoorbruvs; 54M)**
```
0.0–14.5s  ONE unbroken shot. Entire premise+problem+reveal narrated.
14.5–45s   14 cuts. The fix happens visually.
45–49s     Payoff shot + four-line factual explainer overlay across the bottom.
```

**Structure C — Slow Ride Under a Title Card (Camping Bros; 84M)**
```
0.0s       Persistent two-line hook title appears and NEVER LEAVES.
0–60s      7 cuts total. 6.85s median shot. Almost documentary pacing.
           Retention is carried by the title's promise, not by cutting.
```

**Structure D — Annotated Accident (Adventuring Coast, Outdoor Ember; 5.6M and 5.1M)**
```
0.0s       The anomalous moment IS frame 0, with a red arrow drawn on it.
0–3s       Persistent bottom title card names the payoff ("THE BIGGEST FAIL OF A BREAKFAST").
3–30s      6–8 cuts. Consequence and reaction.
```

**Yours currently — Structure E (Multi-Beat Recap)**
```
0–2s       Letterboxed wide shot, often dark, subject ~40% of frame.
0–127s     20 cuts, 4.5s median shot, covering 3–4 UNRELATED beats
           (dinner → lost pad → strangers → frozen locks → walk home).
End        Mid-sentence, on a filler caption ("that's"). No payoff frame, no loop.
```

**This is the structural diagnosis: you are producing a *summary* where they produce a *moment*.**
Your channel is literally named "Wild Recaps" and the format follows the name. In a Shorts feed the
recap format has no hook, because a summary's first beat is by definition not its best beat.

### 4.3 Text-on-screen: the three-layer system

The hits use up to three independent text layers. You currently use one and a half.

| Layer | What it does | Who uses it |
|---|---|---|
| **L1 — Persistent hook card** (top or bottom, stays whole video) | Makes mid-video arrival legible; re-promises the payoff | Camping Bros (84M), Adventuring Coast (5.6M) |
| **L2 — Karaoke captions** (mid-frame, 1–3 words, all-caps, heavy black stroke) | Sound-off comprehension | All six |
| **L3 — Annotation / explainer** (red arrow at the reveal; factual block at the payoff) | Directs the eye; adds the transformation | Outdoor Ember, Adventuring Coast (arrows); Outdoorbruvs (explainer) |

**Your L1 exists but is wrong** (`Lost pad. Honest strangers. Frozen truck.` — three mundane nouns
in sentence case, no stake, no colour emphasis). **Your L2 is broken** — captions read `Uh`,
`Went`, `that's`, `Fahrenheit`: single filler words, sentence case, thin drop shadow, and they land
*in the blur bar below the video*, not over the image. **Your L3 does not exist.**

---

## 5. RETENTION ENGINEERING

What actually holds attention here, ranked by strength of evidence:

1. **The moment is not finished when the video starts.** Every hit drops you into an
   already-running problem (car won't start, boy has wrong boots, walrus is dead, plane is under
   the water). The unfinished action *is* the open loop. No verbal "wait for it" needed.
2. **A stated stake in the first sentence** — a temperature, a dollar figure, or a danger.
   `-20`, `0°F`, `$800`, `−60 boots`, "I don't know what killed this".
3. **A persistent card that re-promises the payoff** (Structure C) — this is what lets an 84M
   video get away with 6.85-second shots.
4. **Payoff placement.** In every hit sampled, the visual payoff lands in the **final 20–25%** of
   the runtime: 45–56s of 56s (WildDen), 45–49s of 49s (Outdoorbruvs), ~28–33s of 33s (Adventuring
   Coast). Never earlier.
5. **Hard stop, no outro.** Zero of the six use an end card, a subscribe animation, or a logo. The
   video ends the instant the payoff lands — which is also what makes them loop cleanly.

Approximate beat map, derived from the sampled hits (45–60s version):

```
0.0 – 3.0s    HOOK      complete spoken claim + stake, over a large face or an annotated anomaly
3.0 – 10s     CONTEXT   one or two cuts establishing where/what — never more
10 – 35s      ESCALATION the problem gets worse or the build progresses, 0.25–0.35 cuts/sec
35 – 50s      PAYOFF    the meal / the fix / the reveal, held longer than surrounding shots
50 – 56s      SNAP OUT  reaction beat, hard cut to black. No CTA.
```

---

## 6. TITLES / CAPTIONS / DESCRIPTIONS

### 6.1 YouTube title — strategically important, high effort

Every channel has a rigid formula. Shared DNA:

- **Third person about the subject**, not first person about you: `He`, `Man`, `Luke`, `His Dad`.
  (WildDen mixes in `I`; you use `My`/`I` on Outdoor Boys' footage, which is the least honest option
  and gains nothing.)
- **One claim per title.** Never a list.
- **A hard number wherever one exists** — `-40 degrees`, `$210,000`, `$800`, `-26°C`, `3 Days`.
- **A survival/peril verb** — *survive, trapped, stranded, almost froze, forced, nearly*.
- **Length 6–15 words.** Long is fine.
- **Emoji: split evidence.** WildDen (highest velocity) uses none. Outdoor Ember and Adventuring
  Coast use 1–3 always. **Not resolvable from this data — test it, don't assume.**

### 6.2 Description — mostly incidental, one exception

Four of six write exactly `Credit - @OutdoorBoys` and nothing else, and get 5.6M–73M views. That is
strong evidence descriptions are **not** driving Shorts distribution.

The exception, Outdoorbruvs, writes 60-word summaries + 28 tags — and their median (76,688) is mid-pack.
**Conclusion: descriptions are a legal/attribution field, not a growth lever.** Yours are currently
longer and better-written than four channels with 100× your views. Stop investing there.

### 6.3 Hashtags — no evidence of causal effect

`#outdoorboys` appears on 100% of Outdoor Ember titles and 0% of WildDen titles. WildDen has the
higher velocity. **Hashtags do not explain the variance.** The one defensible use is
`@OutdoorBoys` / `#outdoorboys` as a *search and related-video* hook for the orphaned 20.3M audience
— Camping Bros puts it in the title, and their retention structure is unusual enough that this is
worth one experiment, not an assumption.

### 6.4 On-screen text — this is where the effort belongs

See §4.3. Specification for your captions, taken from measured hits:

- **Position: over the image at ~45–50% frame height.** Never in a bar, never below the video.
- **Style: ALL CAPS, bold condensed sans, white, 6–8px black stroke.** Yours is sentence-case
  with a soft shadow — invisible against snow, which is your entire background.
- **Chunking: 2–4 words that form a meaningful unit.** Never `Uh`, `Went`, `that's`, `Fahrenheit`.
  If a chunk isn't a phrase, merge it with the neighbour.

---

## 7. THUMBNAIL / PREVIEW-FRAME STRATEGY

**Direct answer: do not spend effort on custom Shorts thumbnails. Spend it on frame 0.**

Reasoning from the evidence, not from general advice:

- Not one of the six sampled hits shows any sign of a designed thumbnail. Their frame 0 *is* their
  preview frame, and it is a raw video frame.
- The Shorts feed serves the video playing, not a still. Custom thumbnails on Shorts affect the
  channel page grid, search results, and the "related" shelf — surfaces that matter only *after*
  the feed has already worked.
- **Where the frame does matter is as frame 0**, and there the evidence is very strong (§3.2):
  face-large or annotated-anomaly wins; gear/terrain/darkness loses.

**So: the rule is not "make a thumbnail". The rule is "your first frame must be your best frame."**
That is a clip-selection decision made in the editor, at zero extra cost.

Secondary, cheap, worth doing: your channel page grid currently shows dark letterboxed stills. A
uniform grid of bright, face-forward first frames is worth having, and you get it for free by
fixing frame 0.

---

## 8. CONTENT SELECTION — the real lever

### 8.1 What the corpus says, across all 1,065 competitor Shorts

**Top-decile subjects, every channel:**
- Extreme cold with a number attached (−20, −40, −45, −60, 0°F)
- An expensive meal cooked in a terrible place ($200–$800 steak, tomahawk, lamb)
- Sleeping arrangement under threat (no tent, no sleeping bag, snow cave, buried 3m, slept on fire)
- Vehicle/equipment failure far from help (car won't start, door frozen shut, truck dead)
- A large dead or dangerous animal (walrus, moose, wolves, bear, grizzly footprint)
- A discovery (WWII bomber, WWII bunker, secret cabin, ancient rock art, giant antlers)
- A child in difficulty (son alone, son crying, son with no fire, boy in rain boots)

**Bottom-decile subjects, every channel:**
- Cooking as *process* (crab, octopus, oatmeal, breakfast without an incident)
- Craft/bushcraft as *process* (knife-making, kiln-building, cow-horn mug, sharpening)
- Site selection, gear explanation, technique demonstration
- Routine hunting/fishing without a peril or a record
- Night footage with no light source in frame

**Your last five uploads are all bottom-decile subjects.** Charcoal kiln (×2), knife-making, burnt
potato, dolly-head bait, lost sleeping pad. That is not bad luck.

The counter-example that proves it is winnable: Outdoor Ember's *"He Cooked an Entire Survival Dinner
Using Only a Few Small Sticks"* — 1.7M views on a cooking-process clip, because the title converts
process into a constraint challenge ("only a few small sticks").

### 8.2 CONTENT OPPORTUNITY MATRIX

| CONTENT TYPE | VIRAL POTENTIAL | WHY IT WORKS | EXAMPLE PATTERN (from corpus) |
|---|---|---|---|
| **Equipment/vehicle failure in lethal cold** | ★★★★★ | Unfinished problem + real consequence + already your best performer (46k) | *His Car Door Froze Shut in the Middle of Nowhere* — 433k on 1 day |
| **Sleeping without the thing that keeps you alive** | ★★★★★ | Stakes stated in the title; payoff is "did he survive the night" | *Buried Alive Alone In A Frozen Ice Shelter* — 590k; your *No Sleeping Bag* — 5.9k, your #5 |
| **Expensive food in extreme cold** | ★★★★★ | Absurd juxtaposition; the dollar figure is the hook | *$800 Steak Dinner Alone in the Frozen Wilderness* — 28M |
| **Large dead / dangerous animal encountered** | ★★★★★ | Pure novelty; frame 0 sells itself | *Dead Walrus on a Deserted Alaskan Island* — 73M |
| **Child in genuine difficulty (resolved)** | ★★★★★ | Parental stakes; guaranteed comment section | *Nathan Wore Rain Boots in 10 Degree Weather* — 54M |
| **Discovery of a man-made thing in the wild** | ★★★★☆ | Curiosity gap that resolves visually | *WWII Bomber Underwater* — 5.1M |
| **A physical record or a stated number** | ★★★★☆ | Number is the hook; works even on process footage | *Won $210,000 By Predicting When The Ice Would Break* — 40k/815k |
| **Weather event that arrives during the clip** | ★★★★☆ | Escalation is built into the footage | *Extreme Cold Blizzard Trapped Me at −30°C* — 11M |
| **Accident / fail with visible consequence** | ★★★★☆ | Frame 0 = the accident | *He Accidentally Dropped His Camping Breakfast* — 5.6M |
| **A counterintuitive fact demonstrated** | ★★★☆☆ | Works only if the demo is visual and the title states the paradox | *Snow Doesn't Just Freeze You — It Can Save You* — your 294 (title good, execution 20s and weak) |
| **Craft/build with a hard constraint named** | ★★☆☆☆ | Only if the constraint is in the title | *Survival Dinner Using Only a Few Small Sticks* — 1.7M vs your *Making a Knife* — 40 |
| **Cooking as process, no incident** | ★☆☆☆☆ | Bottom decile on all six channels | AdvntrNest octopus/crab clips — 21k–32k (their floor) |
| **Gear explanation / site selection** | ★☆☆☆☆ | Lowest measured — WildDen's worst video is this | *Alone When The Storm Hit* — 3,900 (frame 0: a wheel in mud) |
| **Competitive eating** | ☆☆☆☆☆ **for this channel** | Different audience entirely; splits your channel signal | Your burger/corn dog clips: 40–1,925 views |

**The competitive-eating content is a real problem, not a minor one.** Nine of your 28 uploads are
food-challenge clips with no relationship to outdoor content. On a 99-subscriber channel, that halves
the amount of consistent signal YouTube has about who to show you to. Either split it to its own
channel or stop.

---

## 9. VISUAL STYLE

Consistent across the winners:

| Element | The winning spec | What you do now |
|---|---|---|
| Aspect / crop | **Full-bleed 9:16 punch-in**, subject fills frame (4 of 6). Blur-bar letterbox acceptable **only** with a persistent hook card (Camping Bros, Adventuring Coast) | Blur-bar letterbox with **no** hook card, or a weak one — worst of both |
| Subject size | Face occupies 40–70% of frame height at t=0 | ~15–20%, mid-shot |
| Brightness at t=0 | Daylight or a visible fire/headlamp in frame; both measured flops are dark | Recent uploads open on night footage |
| Grade | Untouched source. No LUT, no filter, on any channel | Untouched — **correct, keep** |
| Caption position | Over the image, ~45–50% height | In the lower blur bar |
| Caption style | ALL CAPS bold, white, heavy black stroke | Sentence case, soft shadow |
| Effects | None, except red arrows and one channel's meme VFX | None — fine |

**One channel-specific advantage worth noting:** AdvntrNest's glowing-eye VFX and Outdoor Ember's
😳 emoji are *branding*, not mechanics. They make a channel recognisable in a feed. You have no
recognisable visual signature at all. That is a P2, not a P0.

---

## 10. AUDIO STRATEGY

**Measured, and the result is a null:** zero silence gaps below −45 dB for ≥0.4 s in **all eight**
sampled files — five competitor hits, one competitor flop, and both of yours. Everyone runs a
continuous bed of source ambience plus light music. Nobody uses strategic silence.

- **No added voiceover anywhere.** Every hook is the subject's own recorded speech.
- **No trending-sound usage observable.** These are music-bedded, not sound-driven.
- Music is present but low and unremarkable; auto-captions tag `[music]` on Adventuring Coast and
  Outdoor Ember, not on WildDen or AdvntrNest, so even that is inconsistent.

**Conclusion: audio is not a differentiator in this niche and not where your effort should go.**
The one thing to check on your side is loudness normalisation (target ≈ −14 LUFS integrated) —
cheap, and quiet Shorts do get swiped. That is a QA check, not a strategy.

---

## 11. PRODUCTION SYSTEM (inferred)

All six run the same pipeline, and it is the one you already have:

```
Outdoor Boys long-form (436 videos, free, public)
   → pick ONE moment
   → crop to 9:16 (punch-in, not letterbox)
   → burn captions + hook card
   → title from a template
   → description = "Credit - @OutdoorBoys"
   → upload
```

No original filming. No AI. No stock. No narration. No scripting. **Every part of their production
approach is reproducible by you today** — you already have the harder half (an automated uploader
four of them apparently lack, given they upload every 1–7 days and two have stopped entirely).

**What they have that you do not is not a tool. It is a selection rule and a text spec.**

### The risk you must price in

- **Four of six have stopped uploading**: Outdoorbruvs (2026-06-05), Camping Bros (2026-07-04),
  AdvntrNest (2026-07-10), Adventuring Coast (2026-07-19). Only WildDen and Outdoor Ember are still
  posting. That is a 67% mortality rate in ten weeks and it is the loudest strategic signal in this
  research.
- There is documented 2026 takedown activity against Outdoor Boys reuploads and reaction channels.
- YouTube's **reused-content** review is separate from copyright and separate from permission, and
  it suspends monetisation channel-wide. Raw re-cuts fail it even with a signed deal.
- **Outdoor Ember's response is the one to copy: they diversified sources** (Spain, Italy, other
  creators' footage) while keeping `#outdoorboys` as a discovery tag.

**Transformation is therefore not a nice-to-have.** The L3 explainer overlay (Outdoorbruvs' rain-boot
physics block) is simultaneously the best retention device in the set *and* the strongest
reused-content defence. Build it in from day one.

---

## 12. CROSS-CHANNEL PATTERN ANALYSIS

### COMMON PATTERNS — several channels, consistent evidence

| # | Pattern | Support |
|---|---|---|
| C1 | Pure Shorts, zero long-form | 6/6 (`no videos tab`) |
| C2 | All footage clipped from Outdoor Boys / similar creators | 6/6 (credits, names, hashtags, identical moments) |
| C3 | **≤60 seconds** | 5/6, 150 consecutive uploads, zero exceptions |
| C4 | Hook = a complete spoken claim containing a stake | 5/5 hits sampled |
| C5 | Rigid title template with a number and a peril verb | 6/6 |
| C6 | Karaoke captions, ALL CAPS, heavy stroke, over the image | 6/6 |
| C7 | No added voiceover, no scripting, source audio only | 6/6 |
| C8 | Continuous audio bed, no silence | 8/8 files measured |
| C9 | Payoff in the final 20–25% of runtime, then hard stop, no outro | 5/5 hits |
| C10 | Process/craft/gear content is the bottom decile | 6/6 |
| C11 | Description is a one-line credit; effort goes into title + on-screen text | 4/6 verbatim identical |

### CHANNEL-SPECIFIC ADVANTAGES — one or two channels, done exceptionally

| Channel | Advantage | Should you copy it? |
|---|---|---|
| Camping Bros | Persistent burned-in hook title card, all video | **Yes — P0.** It is the only thing making their long format viable, and your format is long. |
| Outdoorbruvs | L3 factual explainer overlay at the payoff | **Yes — P1.** Retention + reused-content defence in one. |
| Outdoorbruvs | 14.5s unbroken verbal hook before the first cut | Test — P2. Fits your longer format. |
| Outdoor Ember | Five named title templates, 258 uploads | **Yes — P0.** Directly automatable. |
| Outdoor Ember | 29s median runtime | Test — P1 (Experiment A). |
| Outdoor Ember | Multi-source diversification | **Yes — P1**, for survival reasons. |
| Adventuring Coast / Outdoor Ember | Red arrow annotation at t=0 | Test — P2. Cheap, 2 hits show it. |
| AdvntrNest | Glowing-eye meme VFX | No. Branding, not mechanics. |
| WildDen | Full-bleed punch-in crop | **Yes — P0.** |

### OUTLIERS — interesting, insufficient evidence, do not act

- **Emoji in titles.** WildDen (best velocity) uses none; Outdoor Ember and Adventuring Coast always do. Unresolvable.
- **Misspelled titles** (Adventuring Coast: *Fialed*, *Iskand*) coexisting with 5.6M views. Suggests titles are read loosely — but n is too small to conclude titles don't matter.
- **AdvntrNest's 21,000-view floor** across 282 uploads. Consistent with a large warm audience; cannot be distinguished from anything else with public data.
- **Camping Bros' 84M single video** — 90.5% of their views in the top decile. Their "system" may be one lottery ticket plus a modest base.
- **The 4-of-6 shutdown.** Could be takedowns, monetisation denial, or operators moving on. Cannot be determined publicly. **Treat as a live risk, not a fact.**

---

## 13. OUR CURRENT SYSTEM vs COMPETITORS

Your stated workflow: `SOURCE VIDEO → identify a good moment → edit → captions/text → visual
treatment → export → automated upload`. The stages are right. The *specification* at four of them is wrong.

### WHAT WE ALREADY DO WELL
- **Same source, same legal posture, same pipeline shape as a 650M-view channel.** The business model is validated.
- **Automated publishing at 1.2 uploads/day** — higher cadence than any active competitor. This is a real asset and it is not hurting you (proof: §0).
- **You can pick a good moment when you try.** *My Car Died at 0°F* (46,357) is a textbook C4 hook: number first, unfinished problem, real stakes. Your #2, #3, #5 are all the same shape.
- **Titles on your winners are already competitor-grade** — *3 Days Arctic Hot Tent — No Sleeping Bag*, *No Sleeping Bag in the Arctic — I Used This Instead*.
- **Like-rate 3.6% median** — people who see it engage.
- **No grade, no filters, no gimmick effects.** Correct, matches all six.

### WHAT WE ARE MISSING
| Missing | Evidence it matters |
|---|---|
| A hard duration ceiling | 150 competitor uploads, zero over 60s |
| Full-bleed punch-in crop | 4 of 6, including both 32M+ hits |
| Readable captions (caps, stroke, over the image, 2–4 word chunks) | 6 of 6; yours read `Uh`, `Went`, `that's` |
| A hook card that states a stake | Camping Bros 84M — the only long-format winner has one |
| Any L3 layer (arrow / explainer) | 3 of 6, and it is your reused-content defence |
| A named title template set | Outdoor Ember: 5 templates, 258 uploads |
| A pre-publish quality gate | You publish everything the pipeline produces |
| Source diversification | Outdoor Ember already migrated; 4 of 6 are dead |

### WHAT WE DO DIFFERENTLY (and worse)
1. **Multi-beat recaps instead of single moments.** *Lost Pad, Honest Strangers & a Frozen Truck* covers four unrelated beats in 127s. Nobody in this niche does this. Your channel name encodes the mistake.
2. **118s median vs their 29–56s.**
3. **Letterbox instead of punch-in** — subject at ~15% of frame instead of 40–70%.
4. **First person on someone else's footage** ("My Car Died", "I Used This Instead") where 5 of 6 use third person. No measured benefit, and it reads as deception.
5. **Two unrelated niches on one channel** — arctic survival and competitive eating.
6. **Long written descriptions** where four channels write one line and get 73M views.

### WHAT WE SHOULD STOP DOING
- **Stop recapping.** One Short = one moment.
- **Stop publishing over 60s** until Experiment A resolves the duration question.
- **Stop uploading competitive-eating clips to this channel.**
- **Stop letterboxing** without a hook card.
- **Stop word-by-word sentence-case captions.**
- **Stop writing long descriptions.** `Credit - @OutdoorBoys` + 3 hashtags.
- **Stop first-person framing** on footage you did not shoot.
- **Stop publishing craft/process clips** unless the title names a hard constraint or a number.

### WHAT WE SHOULD START DOING
Everything in §14 and §15.

### WHAT WE SHOULD TEST
§16 — eight ranked experiments, with the confound in §1.3 explicitly designed around.

---

## 14. THE NEW SHORTS FORMULA

Two tracks. **Run Track A as the default.** Track B exists because Camping Bros proves the long
format can work, and because your own within-channel data (§1.3) does not confirm that short is better.

### TRACK A — "Moment" (default, 30–55s)

**1. SOURCE SELECTION**
Scan the Outdoor Boys long-form for moments that match a ★★★★☆+ row in §8.2. Reject anything whose
one-line description is a *process*. Test: can you write a title containing a number and a peril
verb about this 40 seconds? If not, skip the clip.

**2. HOOK SELECTION**
Find a sentence Luke actually says that is (a) grammatically complete, (b) contains a number or a
named danger, and (c) does not depend on anything said before it. **Start the Short on the first
word of that sentence.** If the best sentence is at 6:42 of the source, that is your in-point —
not 6:30 where the segment "begins".
Reject openings that are: a plan ("I think it's time to…"), a pleasantry ("Oh that's good"), or a
process narration ("Got some peanut oil here").

**3. OPENING FRAME**
Frame 0 must be one of: a face at ≥40% of frame height, mid-expression; **or** the anomalous object
with a red arrow drawn on it. Never gear, terrain, or an unlit night shot. If frame 0 is dark, move
the in-point.

**4. CONTEXT** — 3–10s. One or two cuts. Establish where and what. If it takes more than two shots, the clip is wrong.

**5. ESCALATION** — 10–35s. 0.25–0.35 cuts/sec. The problem gets worse or the build progresses. Never cut away to an unrelated beat.

**6. PAYOFF** — final 20–25% of runtime. The meal, the fix, the reveal, held ~1.5× longer than surrounding shots. Land on a reaction if one exists.

**7. ENDING / LOOP** — hard cut immediately after the payoff beat. **No outro, no subscribe card, no logo** (0 of 6 use one). Ideally the last frame is visually similar to frame 0.

**8. CAPTIONS** — ALL CAPS, bold condensed sans, white, 6–8px black stroke, no box. Anchored over the image at 45–50% frame height. **2–4 words per card, always a meaningful phrase.** Hard rule: reject any card that is a single filler word.

**9. HOOK CARD (L1)** — 2 lines, top 12% of frame, persistent for the whole video. Structure: `[CONDITION] / [CONSEQUENCE]`, with the consequence in orange or yellow.
*Camping in −40 degrees / **almost froze to death***.
Must contain a number or a named danger. Never a list of nouns.

**10. ANNOTATION (L3)** — where there is a specific thing to see, draw a red curved arrow at it in the first 2 seconds. At the payoff, optionally a 3–4 line factual explainer block across the bottom (Outdoorbruvs pattern). **This is also the transformation layer for reused-content compliance — treat one L3 element per Short as mandatory.**

**11. AUDIO** — source audio untouched, light bed, no silence, normalise to ≈ −14 LUFS. No voiceover.

**12. FINAL PACKAGING**
- Title from the template library (§14.3). Third person. One claim. A number. 6–15 words.
- Description: `Credit - @OutdoorBoys` + `#Shorts #Survival #Alaska`. Nothing else.
- No custom thumbnail. Frame 0 is the thumbnail.

**13. QUALITY GATE** — §15. Below 70, do not upload.

**14. UPLOAD** — existing automation, unchanged.

### TRACK B — "Long Moment" (55–120s, only with full L1+L3)

Same as Track A with three changes, modelled on Camping Bros (84M at 60s, 0.12 cuts/sec) and
Outdoorbruvs (54M with a 14.5s unbroken hook):
- **The L1 hook card is mandatory and non-negotiable.**
- Opening shot may run unbroken to 15s if the narration is a complete story with a reveal.
- Still exactly **one** narrative beat. Length comes from dwelling on one thing, never from adding a second.

**Hard rule: never exceed 120s until Experiment A and B are resolved.** Your 176s and 165s uploads got 40 views each.

### 14.3 Title template library (derived, not invented)

| # | Template | Source evidence |
|---|---|---|
| T1 | `He/Man [verb]ed [X] to Survive [extreme condition]` | WildDen, AdvntrNest |
| T2 | `[Number/Temperature] — [what went wrong]` | Camping Bros, your 46k |
| T3 | `He [verb]ed [X]… And It Actually Worked` | Outdoor Ember |
| T4 | `This Might Be the [superlative] [X] Ever [Made/Attempted]` | Outdoor Ember |
| T5 | `[Person] [did surprising thing] and [consequence]` | Outdoorbruvs |
| T6 | `Man Finds [rare/anomalous thing] in [place]` | AdvntrNest 73M, Outdoor Ember 5.1M |
| T7 | `Stranded/Trapped [where] He [action] to Survive` | WildDen, AdvntrNest |
| T8 | `No [essential item], [temperature] — [question]?` | your own 1,925-view Short |

**Banned:** multi-clause lists (`A, B & C`), first person on borrowed footage, process nouns as the subject.

---

## 15. SHORTS QUALITY SCORECARD

Reweighted from the research: hook and content selection carry most of the measured variance, cut
rate carries almost none. Total 100.

| Criterion | Max | Score guide |
|---|---:|---|
| **CONTENT SELECTION** | **20** | 20 = ★★★★★ row in §8.2. 12 = ★★★☆☆. **0 = process/gear/site-selection with no constraint named.** |
| **HOOK — SPOKEN** | **15** | 15 = complete sentence with a number or named danger, self-contained. 8 = complete but no stake. **0 = plan, pleasantry, or mid-sentence filler.** |
| **HOOK — FRAME 0** | **15** | 15 = face ≥40% of frame mid-expression, or annotated anomaly, bright. 8 = person visible but small. **0 = gear/terrain/dark.** |
| **SINGLE BEAT** | **10** | 10 = one narrative beat start to finish. 5 = one beat plus a short digression. **0 = a recap of several beats.** |
| **DURATION** | **10** | 10 = 30–55s. 7 = 55–75s. 4 = 75–120s. **0 = >120s.** |
| **TEXT SYSTEM** | **10** | 4 = L1 hook card with a number/danger; 4 = L2 caps captions over image in 2–4 word phrases; 2 = an L3 arrow or explainer. |
| **PAYOFF** | **10** | 10 = clear visual payoff in the final 25%, held long. 5 = payoff exists but early or rushed. **0 = no payoff / ends mid-sentence.** |
| **CROP** | **5** | 5 = full-bleed punch-in. 3 = letterbox **with** a full-width L1 card. 0 = letterbox without. |
| **TITLE** | **5** | 5 = matches a T1–T8 template, third person, one claim, has a number. 2 = readable but generic. 0 = list or first-person. |

**Bands**
- **90–100** — publish immediately.
- **80–89** — strong; publish.
- **70–79** — publish only if the deficit is in TEXT SYSTEM or CROP (fixable in one pass); otherwise rework.
- **Below 70** — reject the clip. Do not re-edit it; go find a better moment.

**Automatic rejections regardless of total:**
- CONTENT SELECTION = 0
- HOOK — FRAME 0 = 0
- SINGLE BEAT = 0
- Duration > 120s

**Calibration against real videos:**
- *My Car Died at 0°F* (46,357): content 20, spoken hook 15, frame 0 ~6, single beat 10, duration 4, text ~4, payoff 8, crop 3, title 5 = **75**. Publishable, and it got your best result — with 25 points of easy upside left on the table.
- *Lost Pad, Honest Strangers & a Frozen Truck* (13): content 0, spoken hook 0, frame 0 0, single beat 0, duration 0, text ~5, payoff 0, crop 3, title 0 = **8**. Four automatic rejections. **Should never have been produced.**

If you run nothing else from this report, run this scorecard.

---

## 16. EXPERIMENT ROADMAP

Format is fixed: what changes / what is held / why / metric / n / what counts as a result.
Primary metric throughout is **views/day at 72h** (your winners hit 1,500–5,100/day; your flops 8–13/day —
the separation is large enough to read quickly). Confirm with Studio's **swipe-away rate at 3s** and
**average view duration %** where available.

### EXPERIMENT A — Duration, confound-controlled ⬅ **run first**
- **Change:** produce each selected moment at **≤55s** and at your current length.
- **Hold:** the same source moment, the same hook sentence, the same captions, the same title. **This is what breaks the §1.3 confound** — same topic, only length differs.
- **Why:** 150 competitor uploads never exceed 60s, but *your own* short videos underperform. Between-channel and within-channel evidence disagree. Nothing else in this report is worth acting on until this is settled.
- **Metric:** views/day at 72h; AVD%.
- **n:** 12 pairs (24 videos), alternating which version publishes first.
- **Meaningful:** the ≤55s version wins ≥8 of 12 pairs, or ≥2× median views/day.

### EXPERIMENT B — Moment vs Recap ⬅ **run in parallel**
- **Change:** single-beat moment vs your current multi-beat recap.
- **Hold:** duration band, captions, crop, title style.
- **Why:** the structural difference between you and all six. Independent of length.
- **Metric:** views/day at 72h; AVD%.
- **n:** 10 pairs.
- **Meaningful:** single-beat wins ≥7 of 10, or ≥2× median.

### EXPERIMENT C — Full-bleed crop vs letterbox
- **Change:** punch-in 9:16 crop vs blur-bar letterbox.
- **Hold:** everything else including the L1 card.
- **Why:** 4 of 6 including both 32M+ hits are full-bleed; your subject is currently ~15% of frame.
- **Metric:** swipe-away at 3s (Studio), views/day.
- **n:** 10 pairs.
- **Meaningful:** ≥20% relative reduction in 3s swipe-away.

### EXPERIMENT D — Caption spec
- **Change:** ALL-CAPS bold, heavy stroke, over the image, 2–4 word phrase chunks vs current sentence-case single words in the bar.
- **Hold:** everything else.
- **Why:** 6 of 6; yours currently render `Uh` and `that's`.
- **Metric:** AVD%, views/day.
- **n:** 10 pairs.
- **Meaningful:** +10% relative AVD, or ≥7 of 10 wins.

### EXPERIMENT E — Persistent L1 hook card
- **Change:** two-line hook card with number/danger and coloured payoff phrase, persistent, vs none.
- **Hold:** everything else, at your current 60–120s length.
- **Why:** the only long-format winner in the set (84M) has one; it is what makes mid-video arrival legible.
- **Metric:** AVD%, views/day.
- **n:** 10 pairs.
- **Meaningful:** ≥7 of 10 wins on views/day.

### EXPERIMENT F — Content selection tier
- **Change:** publish only ★★★★★ rows from §8.2 for 3 weeks; log the ★★☆ and ★☆ moments you rejected.
- **Hold:** production spec constant (whatever A–E have settled by then).
- **Why:** every competitor's bottom decile is process content; so are your last five uploads.
- **Metric:** median views/day across the 3-week block vs the previous block.
- **n:** ~25 uploads.
- **Meaningful:** median views/day ≥3×.

### EXPERIMENT G — Third person vs first person
- **Change:** `He/Man` titles vs `I/My`.
- **Hold:** everything else.
- **Why:** 5 of 6 use third person on borrowed footage; you use first. Cheap to test, and third person is also the honest option.
- **Metric:** views/day.
- **n:** 10 pairs.
- **Meaningful:** ≥7 of 10.

### EXPERIMENT H — Niche purity
- **Change:** move competitive-eating clips to a separate channel for 4 weeks.
- **Hold:** outdoor upload cadence.
- **Why:** 9 of 28 uploads are off-niche on a 99-sub channel.
- **Metric:** median views/day of outdoor uploads, before vs after.
- **n:** 4 weeks each side.
- **Meaningful:** ≥50% lift in outdoor median. **Note: not blindable and confounded with A–G — run it last, or accept it as directional only.**

### Later, once A–F have settled
- **I:** red-arrow annotation on frame 0 vs none (n=10).
- **J:** L3 factual explainer block at the payoff vs none — measures retention *and* de-risks reused-content (n=10).
- **K:** `@OutdoorBoys` inside the title (Camping Bros pattern) vs description-only (n=10).
- **L:** emoji in title vs none — the one genuinely unresolved packaging question (n=12).
- **M:** 14.5s unbroken verbal hook (Outdoorbruvs pattern) vs fast-cut opening, within Track B (n=8).
- **N:** second source creator — begin diversifying off Outdoor Boys (n=15, measured as median views/day vs Outdoor Boys clips over the same window).

**Discipline:** run A, B, C, D in parallel — they touch different stages and can be crossed. Do not
run E–G until A and B report. Never change two things inside one experiment arm.

---

## 17. FACTS vs HYPOTHESES vs UNKNOWN

### OBSERVED FACTS
1. All 6 competitors and recapedlab clip Outdoor Boys (20.3M subs, 436 videos, retired May 2025). Verified in descriptions, titles and duplicated source moments.
2. All 6 have zero long-form uploads.
3. Five of six never exceed 60s across their last 30 uploads (150 videos, zero exceptions). recapedlab's median is 118s with 23 of 28 over 60s.
4. **On 2026-08-05 recapedlab published 8,162 / 249 / 40 views. On 2026-08-01: 46,357 / 659 / 98.** Same day, same pipeline, 200–473× spread.
5. Cut rate does not separate hits from flops: the 829-view flop cuts fastest (0.39/s); the 84M hit cuts slowest (0.12/s).
6. Zero silence gaps in all 8 sampled files, ours and theirs.
7. recapedlab's like-rate (3.6% median) is **higher** than every competitor's (1.9–2.4%).
8. recapedlab's last five uploads (Aug 6–9) are all craft/process subjects — the bottom-decile category on all six competitor channels.
9. Four of six competitors stopped uploading between 2026-06-05 and 2026-07-19.
10. Adventuring Coast: 4,320 subs, 30,000 median views. recapedlab: 99 subs, 604 median.

### STRONG HYPOTHESES
- **H1 — Clip selection is the primary variable.** Supported by: the flop/hit subject split on all six channels (§8.1); the hook-sentence rule holding on 9 of 9 sampled videos; your own hits and flops splitting the same way. This is the strongest conclusion in the report.
- **H2 — The multi-beat recap format is structurally wrong for the Shorts feed.** No competitor does it; your worst videos are your most recap-like; a summary's first beat is not its best beat.
- **H3 — Frame 0 content matters a great deal.** Both measured flops and both of your sampled videos open on dark/small/gear frames; all five hits open on a large face or an annotated anomaly.
- **H4 — Your recent 13–40-view videos never reached cold traffic.** Their like-rate is 5–8% versus 1.5% on your 46k hit and 1.9–2.4% on competitor hits. A video seen mostly by subscribers has a high like-rate; a video that escapes into the feed has a low one. **Watch this metric — >4% like-rate at low views means the Short never left the warm audience.**
- **H5 — The decline is a shift in what you selected, not a penalty.** Fact 4 rules out channel-level suppression. Facts 8 + 10 explain the level. Note that Aug 8–9 videos are only 1–2 days old and are therefore partly confounded with age — but winners in this feed show 1,500–5,100 views/day from day one, so 13 views on day 1 is not "waiting".

### WEAK HYPOTHESES (plausible, need testing)
- **W1 — Duration.** Strong between-channel evidence, contradicted by your own within-channel data (§1.3). Experiment A exists to resolve this and nothing should be assumed until it does.
- **W2 — Letterbox crop suppresses swipe-through.** Correlational only.
- **W3 — Caption legibility affects retention.** Plausible mechanism (thin sentence-case text on snow), untested.
- **W4 — Off-niche competitive-eating content dilutes channel signal.** Standard reasoning, no direct evidence in this data.
- **W5 — First-person titles on borrowed footage hurt.** No evidence either way; WildDen uses "I" and does fine.
- **W6 — The 4-of-6 shutdown is takedown-driven.** Documented 2026 takedown activity exists, but the cause of each shutdown is not public.

### UNKNOWN — cannot be determined from public data
- Impressions and swipe-away rate on any video, yours or theirs.
- Whether your recent Shorts were served to non-subscribers at all.
- Whether any of your videos carry a Content ID claim or a limited-distribution flag.
- Whether the four dormant channels were penalised or simply stopped.
- Whether their view counts include paid promotion.
- Actual audience retention curves.

### WHAT I NEED FROM YOUR YOUTUBE STUDIO TO CLOSE THIS

Highest value first:

1. **Studio → Content → Shorts, "Impressions" + "Impressions click-through rate" columns**, last 30 days, exported. This is the one thing that distinguishes *"YouTube didn't show it"* from *"YouTube showed it and people swiped."* It is the single most important missing number and it is Studio-only — not available in the Analytics API.
2. **Audience retention curve for `PT88rRF1YM8` (46k) and `mIXgfwLFMB8` (13)** — screenshots. Tells us where viewers leave and whether the 3-second hook is the failure point.
3. **Traffic source breakdown** for the last 20 Shorts (Shorts feed vs Browse vs Search vs Subscriptions). If recent uploads show ~0% Shorts feed, that is a distribution problem, not a content problem.
4. **"Viewed vs swiped away" ratio** (Studio → Analytics → Reach) for the last 20 Shorts.
5. **Any Content ID claims, copyright strikes, or monetisation flags** — Studio → Content, and the Copyright tab. Also check for any "limited or no ads" / reused-content notice.
6. **Returning vs new viewers** for the last 30 days, to confirm or kill H4 directly.
7. **Confirmation of whether the competitive-eating clips come from a different source creator**, and whether you have any permission arrangement with any source.

---

## 18. WHAT WE SHOULD CHANGE — prioritised

### P0 — CRITICAL (this week; these are where the measured variance lives)

| # | Change | Evidence |
|---|---|---|
| P0.1 | **Adopt the §15 scorecard as a hard publish gate.** Nothing below 70 ships. | Your 13-view video scores 8 and hits four automatic rejections |
| P0.2 | **One Short = one moment.** Delete the recap format. | No competitor does it; your worst videos are your most recap-like |
| P0.3 | **Hook rule: start on a complete spoken sentence containing a number or a named danger.** | Holds on 9 of 9 sampled videos |
| P0.4 | **Frame 0 = large face or annotated anomaly, bright.** Never gear, terrain or an unlit shot. | Both flops and both of yours violate it; all five hits obey it |
| P0.5 | **Cap at 120s immediately; run Experiment A to find the real ceiling.** | 150 competitor uploads ≤60s; your 165s and 176s got 40 views |
| P0.6 | **Fix captions: ALL CAPS, heavy black stroke, over the image, 2–4 word phrases.** | 6 of 6; yours render `Uh`, `Went`, `that's` |
| P0.7 | **Stop publishing craft/process clips** unless the title names a constraint or a number. | Bottom decile on all six channels; it is your last five uploads |

### P1 — HIGH IMPACT (next two weeks)

| # | Change | Evidence |
|---|---|---|
| P1.1 | **Persistent L1 hook card**: `[CONDITION] / [CONSEQUENCE]`, consequence in orange. | Camping Bros 84M — the only long-format winner has one |
| P1.2 | **Full-bleed punch-in crop** replacing blur-bar letterbox. | 4 of 6 including both 32M+ hits |
| P1.3 | **Title template library T1–T8**, wired into the pipeline. | Outdoor Ember: 5 templates, 258 uploads |
| P1.4 | **L3 transformation layer** — one arrow or explainer block per Short, mandatory. | Retention device *and* reused-content defence; 4 of 6 competitors are dormant |
| P1.5 | **Move competitive eating off this channel.** | 9 of 28 uploads off-niche on a 99-sub channel |
| P1.6 | **Cut descriptions to `Credit - @OutdoorBoys` + 3 hashtags.** | 4 of 6 do exactly this and get 5.6M–73M |
| P1.7 | **Begin sourcing a second creator's footage.** | Outdoor Ember already migrated; the archive is finite and contested |

### P2 — USEFUL

- P2.1 Third-person titles instead of first person (Experiment G) — also the honest framing.
- P2.2 Red arrow annotation on frame 0 (2 hits use it).
- P2.3 Loudness normalisation to ≈ −14 LUFS (QA, not strategy).
- P2.4 Payoff placed in the final 20–25% of runtime.
- P2.5 Hard stop after the payoff, no outro (0 of 6 use one — check you don't).
- P2.6 A recognisable visual signature for feed identity.

### P3 — EXPERIMENTAL
- P3.1 Emoji in titles (genuinely unresolved).
- P3.2 `@OutdoorBoys` inside the title (Camping Bros pattern).
- P3.3 14.5s unbroken verbal hook for Track B (Outdoorbruvs pattern).
- P3.4 Faster cutting (0.30–0.35 cuts/sec) — **lowest priority; cut rate did not separate hits from flops in this sample.**

---

## 19. BIGGEST OPPORTUNITIES

1. **Clip selection is the whole game.** Your 46k video and your 13-view video came off the same source channel, through the same pipeline, on the same automation, eight days apart. The only difference was which 100 seconds got chosen and where it started. Everything else in this report is second-order.
2. **The scorecard is the highest-leverage artefact here.** It converts every finding into a gate an automated pipeline can enforce. Your worst video scores 8/100 and fails four automatic checks — it would never have been produced.
3. **Adventuring Coast proves the ceiling is not subscribers.** 4,320 subs, 30,000 median views, 7× more views per sub than the 405k channel. There is no follower gate on this niche.
4. **The 60-second question is worth one clean experiment and could be a step-change.** Five channels, 150 uploads, zero exceptions — against your own contradictory within-channel data. Resolve it properly (Experiment A) rather than guessing; the answer either doubles your output ceiling or saves you from a wrong turn.
5. **You have the automation the market is losing.** Four of six competitors stopped uploading in ten weeks. You publish 1.2/day automatically. If selection quality reaches theirs, the cadence advantage compounds.
6. **The three-layer text system is cheap and nobody does all three.** Camping Bros has L1, Outdoorbruvs has L3, everyone has L2. A pipeline that reliably renders all three would package better than any single competitor.
7. **Transformation is a moat and a shield at the same time.** The L3 explainer is the best retention device measured *and* the strongest reused-content defence. Building it in is the difference between a business and a channel waiting to be suspended.
8. **Source diversification is now urgent, not strategic.** The archive is finite, six operators are cutting it, takedowns are documented, and the most systematised channel in the set has already migrated.
9. **Like-rate is a free diagnostic you already have.** Above ~4% at low views = the Short never left your warm audience. Log it per video; it tells you distribution from public data alone.
10. **Your titles are already good; your clips are not.** *3 Days Arctic Hot Tent — No Sleeping Bag* is a competitor-grade title. It was attached to a 106-second recap. Close that gap and the same titles start working.

---

## APPENDIX — reproducing this

```
runs/                    wd-top-32M, an-top-73M, ob-top-54M, cb-top-84M, oe-top-5.1M,
                         ac-top-5.6M, ac-flop-829, wd-flop-3.9k, rl-top-46k, rl-flop-13
scratchpad/yt/           *_shorts.json (full corpora), *_recent30.txt, recapedlab_full.txt
scratchpad/              analyze.py, titles.py, ids.py, dur.py, vel.py, decline.py
```

Sources for the source-channel status:
[Wikipedia — Luke Nichols](https://en.wikipedia.org/wiki/Luke_Nichols) ·
[Deseret News — is Outdoor Boys back](https://www.deseret.com/lifestyle/2025/11/05/outdoor-boys-luke-nichols-new-youtube-videos-alaska-hunting-fishing/) ·
[LADbible — why he quit](https://www.ladbible.com/entertainment/youtube/outdoor-boys-youtube-luke-nichols-real-reason-he-retired-quit-channel-843880-20251215) ·
[Dexerto — unfinished projects](https://www.dexerto.com/youtube/outdoor-boys-confirms-he-has-unfinished-projects-despite-final-youtube-videos-3294817/) ·
[vidIQ — YouTube reused-content policy 2026](https://vidiq.com/blog/post/youtube-reused-content-policy-guide/)
