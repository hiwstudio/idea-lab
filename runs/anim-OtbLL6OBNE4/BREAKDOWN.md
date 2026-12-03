# Breakdown — "How to Make Viral Animated Shorts Using Claude (Full Workflow)" (Mr omi)
Link: https://youtu.be/OtbLL6OBNE4 · 11:52 (712 s) · 9 chapters · uploaded 2026-11-01 · ~1.19M views, 28.6k likes (at fetch, 2026-11-18)
Channel: Mr omi (@mr_omix), 19.2k subs, 11 long-form tutorials, no Shorts tab.
Free skill: https://github.com/mromidev/claude-animated-shorts (MIT code; cloned read-only to ./skill-repo, nothing run)
Sources: transcript.txt (faster-whisper small, YouTube subs blocked by 429), frames/ (62 frames, every 15 s + scene cuts, all looked at), ref/ (2 top reference shorts, 9 frames each, looked at), skill-repo/SKILL.md + STYLE_BIBLE.md.

## 0. The correction that matters
The channel with the views is NOT his. "This one has 29 million views… That channel is brand new and its last 80 shorts got over 200 million views. The other one, that's mine." (00:00-00:12). The reference is **Ricks Clips** (@RicksClips3000, shown on screen at t0005/c0008, never named in voice). His own short "The Bridge That Fell for a Song" is shown under @mr_omix, but his channel has no public Shorts tab, so its numbers can't be measured. What got *his* views is the tutorial itself (1.19M, his best by ~7x).

## 1. Concept (the reference channel, per him + the bible)
- Niche: 55-70 s "weird true story / how-it-works" shorts — history, science, psychology ("The Ancient Jar That Warned an Empire", "Why Perfect Railroads Don't Work", "The Instinct That Makes You Crash", "Your Brain's Secret Idea Zone").
- Look: **flat 2D bean-head cartoon characters standing in a saturated, ink-outlined 3D world** (00:36). He says most copies "look trash" because they miss micro-animation, small camera moves, shading and light, which you only catch by checking at 30 fps (01:02-01:14).

## 2. His pipeline, step by step
1. **Get references (00:42-01:32).** Claude downloads the last 20 shorts in the style and watches them at full 30 fps. Frame t0080 shows the prompt: go to the channel, watch the latest 20 at 30 fps, study lighting, contrast, shadows, the script, camera, sound, effects. Gotcha: YouTube served the German dub, so it pulled the original English track and transcribed all 20 itself (01:46-01:56; frame t0110 shows the German captions).
2. **Measure, don't opine (03:10-03:48).** Claude wrote its own tool: 2 s = one 60-frame contact sheet (549 sheets, frame c0202), phase-correlation camera tracking (t0215, t0575), hard-cut flags, brightness/contrast/saturation per short. Output: STYLE_BIBLE.md (t0095, t0140, t0230). His tip: "You can't recreate an opinion, you can recreate a number."
3. **Script formula (01:44-02:37), all 20 follow it:**
   - Hook = a paradox stated as fact in sentence 1, no intro ("They buried a man alive with a bell tied to his finger").
   - Setting in 1-2 lines → escalation in 3-6 beats (people mock or doubt, stakes climb) → mystery beat → pivot on **"You see,"** (14/20) into the real mechanism, often via an everyday analogy → ironic payoff in the last line; the video ends on the last word.
   - Delivery about 3.7 words/s, almost no dead air, one male narrator, -14 LUFS, heavily compressed.
   - One-word captions (the reference uses them; his rule is no captions).
4. **Story selection (03:50-04:53).** Same format, own story. He dropped his first topic (time slowing in danger) because the reference already had it at 5.7M. Picked 1831 Broughton bridge (74 soldiers marching in step). Claude fact-checked everything first, and a fact became the best joke: "Luckily the river was only two feet deep. Unluckily, the river was only two feet deep."
5. **Build (04:55-06:28).**
   - Started in Blender with a 5 s look test (t0305 courier character, t0320 Blender). The camera flew past the character.
   - Hunch: the reference is made in **three.js**, so everything moved to three.js rendered frame by frame through **Remotion** (@remotion/three) (05:29-05:45; t0335 chat "I think his animation is probably on 3D… Three.js").
   - World: 37 free **Kenney CC0** low-poly models (t0350), recoloured. Every texture (grass, cobbles, roofs, water) painted by code with Canvas2D.
   - Characters drawn in code (Canvas2D "Pen" API) as camera-facing billboard cards, 14 faces.
   - Custom ink-outline post effect (t0380 shader `InkEffect`).
   - 15 shots, 2,025 frames, working about 1 h after the switch.
   - Check **stills before video**: the stills caught a camera inside a house, teal trees, and a chain in front of faces.
6. **"Why it looked cheap" (06:44-07:33).** Side by side (t0395) his frame was dull. He prompted (t0410): analyze frame by frame, use 10 agents. The diagnosis (t0455): no ink, pastel colour, plain textures, everything sharp, circle heads and chunky clip-art bodies.
7. **Agent team (07:35-08:35).** 12 agents on Claude "Opus 5.5 Ultracode" (UI label):
   - 7 analysts, one each for colour, ink, light/shadow, textures, characters, depth/framing and motion. Each writes measured numbers to references/reports/*.md (t0470 compare folder).
   - 1 sound agent.
   - 4 rebuilders: camera, world, characters, final look. Each works in its **own sandbox copy and owns its own files**, then a script merges them file by file (t0500 bridge_merge.py OWN map).
   - Tip: "don't just split the jobs, split the files."
   - Total run time: 10 hours (08:30).
   - Fresh Opus "verifier" scores side-by-side sheets out of 10 per area each round. Scores went from 5/3/4/5/4/7/4/6 to about 7/5-6/5-6/6/5-6/7/6-7/6-7.
8. **What they found (08:35-09:44).**
   - The ink pass ran in the same step as the blur, which wiped it out. Ink must be its own pass before the blur.
   - The blur was too weak.
   - The camera snapped in 3 frames; the reference glides about 23 frames with ease in/out.
   - No pure black in the reference; sunset shadows are purple, not brown.
   - Bodies are 3.5 heads tall, and his limbs were 5x too thick.
   - His own notes were wrong: the reference heads are *rounder*, and the camera moves in 65% of frames (slow push-ins), not "still 80%".
9. **Sound.** Synthesized SFX plus an original march score made in Python (sfx_gen.py, music.py, mix.py), ducked under the voice. Mix: music +3 dB, SFX -6 dB. Voice: "record or generate voice.wav", then word timings (words.json) drive everything. He doesn't say which TTS or VO he used.
10. **Render.** `npx remotion render … --codec h264 --crf 16 --scale 1.3333` gives a 2K vertical 1440x2560 at about 4 fps (≈10 min for 67 s). Then mux the audio, run frame-by-frame QA (black, white, frozen and pop frames, loudness).
11. **Titles/thumbnails.** Not covered for the short. His own tutorial packaging: "How to Make X Using Claude (Full Workflow)" plus a free GitHub skill as the hook, with a paid Skool upsell ($67/$97 tiers seen at t0590 belong to a competitor's app he contrasts against, 09:47).

## 3. Style rules (measured; from STYLE_BIBLE + SKILL.md)
- 1080x1920, 30 fps, 55-70 s. Voice starts on frames 1-4. No intro or outro.
- 2D flat bean-head characters: about 3.5 head-heights, stick limbs about 0.055 of head width, ink-dot hands, plum outline #201628-#2f1d28 thicker on the shadow side, no blush or eye highlights.
- Characters are **lit by the scene** and cast contact shadows; they are not pasted on.
- 3D world: hand-painted textures, saturated colour (sat 0.38-0.65), near-black ink about 3 px on silhouettes and creases only, warm key light with blue/violet shadows, fog in the horizon colour, no pure black (p5 about 0.23).
- Lighting follows the story: noon for the setup, then sunset, then night-blue at the "You see" explanation.
- Camera: almost no hard cuts (0-1 in 12/20 videos). Transitions are continuous moves: follow an object, whip pans, fly-throughs, 6-8 f crossfades. Glides of 18-40 f with smootherstep easing. Every hold creeps in at 0.15-0.35%/frame. Impact shakes decay over 7 f. Dutch rolls of 4-5°.
- Depth of field on about 1/3 of screen time (close-ups and medium shots); wides stay sharp.
- Every sentence is illustrated literally, and props carry the joke. FX are flat 2D sprites in 3D (sparkles, dust puffs, speed lines).
- Reference frames I checked (ref/sheet_*.jpg) confirm all of this: gold dragon jar in a lit throne room, night-blue palette for the explanation, golden-hour ending, saturated train and canyon with ink lines and one-word captions.

## 4. Claims vs data
| His claim | What the data shows |
|---|---|
| Ref video "29 million views" | Top two now 35.0M (Ancient Jar) and 30.1M (Perfect Railroads), both 65 s ✔ |
| "Brand new, last 80 shorts got over 200M" | 153 shorts listed; last 80 sum ≈331M; all 153 ≈467M; 195k subs. Last-30 median 9.35M, 26/30 ≥1M. Median of last 80 only 0.91M, so the explosion is recent ✔ (understated) |
| His method reproduces the look | Plausible from frames (t0395, c0676, c0612): close, but visibly a step behind. His own verifier scored only 5-7/10 |
| His short got views | **Unverified**: no public Shorts on his channel. The tutorial got 1.19M |
| "Micro-details at 30 fps are why copies look trash" | His opinion. Supported by his own measurement: the camera moves in 65% of frames |
| Hook/"You see" formula drives views | Measured as consistent (20/20, 14/20), but correlation, not proof |

## 5. Cost / time
- Look test: minutes. Shots working about 1 h after moving to three.js. The look-match loop took 10 h of Claude agent time (12 agents, Opus-tier). A 2K render takes about 10 min.
- He gives no dollar cost. 12 Opus-tier agents for 10 hours is a heavy token bill; expect tens to hundreds of dollars for the first style. Later shorts reuse the template, so the real per-video cost is the script, the voice, story.ts camera keys and a world remix, which is unknown but likely several hours.
- Disk: Remotion bundles leaked about 110 GB of temp files.

## 6. HIW Studio fit
**Transfers directly (same stack):** HIW is already Remotion + code-drawn characters, so this is a three.js layer on the same renderer. Usable now:
- **Measure-a-reference tooling**: contact sheets of 60 f / 2 s, phase-correlation camera speed, cut detection, luma and saturation stats. This fits `style:extract` / remotion-hub reference-kit, and those numbers become the style's source.md.
- **Camera grammar as code**: smootherstep glides of 18-40 f, a creeping push-in on every hold, flip-sign impact kicks over 7 f, 4-5° rolls, follow-the-object transitions instead of hard cuts. This can go straight into HIW motion presets for the existing SVG puppets.
- **Lighting-follows-story**: change the palette or grade per beat (warm setup, then night-blue at the explanation). HIW scenes can switch background palettes on the "here's why" beat.
- **Script beats**: a paradox hook in line 1 and a pivot phrase into the mechanism. HIW's own version: "Ancient brain" is the "You see" moment, and the analogy is the modern problem.
- **Process**: still-frame checks before any render; a verifier scoring side-by-sides out of 10 per area; split files, not jobs, when several agents work in parallel.
**Doesn't transfer:**
- Ricks Clips' bean-head characters or look 1:1 (it's their brand; HIW rules: take the style, not the property).
- The reference frames bundled in the repo (copyrighted study material; don't ship them).
- One-word captions (HIW already has its own caption system).
- A 10-hour, 12-agent look-match for every video (that cost is once per style, not per video).
- The march-music synth: fine as an idea, but HIW already has an audio path.
**New styles this opens up:**
1. **"HIW in 3D"**: the existing Human + Ancient Brain puppets as lit 2D billboard cards in a three.js painted world (a savanna, a cave, an office, a phone screen), with ink post and DOF. Same characters, a far more premium look.
2. **Lighting-as-narrative variant** of the current 2D style: no 3D, just grade and palette shifts plus the camera grammar.
3. **Low-poly 3D world** (his other tutorial got 51k), which is cheaper and uses Kenney CC0 kits.
4. Stick HIW could get a 3D paper-diorama variant later. That's a lower priority.

## 7. Risks
- The real risk: his own result still scored 5-7/10 against the reference after 10 h. "Close" is not "as good," and a 3D layer is a new engine surface (three.js + R3F in Remotion, shader passes, disk leaks). Prove it on a 5 s still-and-glide test before committing a channel to it.
- The style is getting crowded: a free skill was released to 1.19M viewers, so copies will flood Shorts.
- Using the repo means pasting third-party code and prompts into HIW. It's MIT-licensed, but review it before any agent runs it on GREATNESS.

## Key frames
- frames/t0005.jpg Ricks Clips channel page (the reference, banner + shorts grid)
- frames/c0008.jpg, t0035.jpg reference shorts (@RicksClips3000, "The Job Nobody Wants in Japan", "Ancient Jar…")
- frames/t0020.jpg, t0275.jpg, c0676.jpg his result "The Bridge That Fell for a Song" (@mr_omix)
- frames/t0080.jpg the "watch the latest 20 at 30 fps, study everything" prompt
- frames/t0095.jpg, t0140.jpg, t0230.jpg STYLE_BIBLE.md in VS Code (format, script formula, picture, camera)
- frames/c0202.jpg, t0215.jpg, t0575.jpg contact sheets + camera-motion graphs (measurement)
- frames/t0305.jpg, t0320.jpg Blender look test (courier character)
- frames/t0335.jpg the chat where he suggests three.js; t0350.jpg Kenney low-poly kit; t0365.jpg story.ts camera code; t0380.jpg InkEffect shader
- frames/t0395.jpg side-by-side his vs reference; t0410.jpg "ours looks cheap… use 10 agents" prompt; t0455.jpg diagnosis list + agent plan
- frames/t0470.jpg compare/ folder (per-topic reports); t0500.jpg bridge_merge.py file ownership; t0530.jpg depth.md measured gap table; t0560.jpg characters.md head measurements
- frames/t0605.jpg SKILL.md "cartoon-3d-short (three.js + Remotion)"; t0590.jpg competitor app pricing ($67/$97)
- frames/c0635.jpg-t0695.jpg teaser for his realistic 3D (Blender) video, not this method
- ref/sheet_VS1Z_Q-Klt8.jpg, ref/sheet_7xS87iActkU.jpg the reference's two top shorts (35.0M, 30.1M)
