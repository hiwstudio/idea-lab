# BREAKDOWN - "How to Make Viral Zelva Animated Shorts With Claude (Free Skill File)"
Run 2026-12-02 (Idea Lab, IDEALAB). Source: https://youtu.be/CmMBSm2IFF4

## Metadata (yt-dlp, 2026-12-02)
- Channel: MIRFAN Studios (UC3IaQxxm2mRwYNoT_d-og1w), 106 subs
- Uploaded 2026-12-02; 1,679 views / 146 likes / 17 comments at fetch; 8:56; 1920x1080
- Description: free "Zelva-style skill file" in a Skool community (skool.com/viral-ai-social-media-studio-2109, free tab, sign-up needed - NOT opened). Credits Zelva Studio (youtube.com/@ZelvaStudio). Says "not sponsored by Kie AI".
- Transcript: YouTube auto-captions (en), 1,864 words = 3.48 words/s. ASR errors: "Zelda"/"Zela" = Zelva, "Kai AI" = Kie AI, "Higsfield" = Higgsfield, "Claw" = Claude, "$35" = on-screen "~$3.50".
- Method: 1 frame per 2 s over the whole video (268 frames, 14 timestamped contact sheets, all read), plus scene cuts at 0.3 (78) and 0.15 (165). Key frames were pulled at full res to read terminal and prompt text.

## Reference channel (proves the style; the views are NOT his)
- Zelva Studio: 33,600 subs; 14 shorts plus 1 long video (200 s, 22k). Oldest short is 2026-11-17 and the newest is 2026-12-01.
- Short views (rounded flat list): 2.8M, 2.2M, 1.5M, 934k, 861k, 740k, 700k, 432k, 128k, 125k, 112k, 84k, 51k, 40k. Median of all 14 is about 566k.
- Measured short: TeyquR714aM, "Why Millions Cheer A Real Killer", 2026-11-22, 105.5 s, 2,829,716 views, 720x1280 at 24 fps.
  - Hard cuts at 0.25: 16, first at 2.8 s, hard-cut median 2.8 s. Changes at 0.15: 44; at 0.10: 91.
  - Read frame by frame at 1 fps: the framing changes about every 1.5-2.5 s, mostly through continuous camera moves (low glide over a body, push into the eyes, top-down, over the shoulder, a pan between scenes). It is not hard-cut editing.
  - Look: flat 2D comic characters with ink outlines and hot-pink skin, in a lit painted world with depth. The palette swings between dusk pink/orange and night blue, with warm interior lamps.
  - Captions: 1-3 words, yellow, bold, lower-middle.
  - Story: a true, little-known history (Pistol Pete, a revenge story) told in about 30 narrated beats, ending with a twist that it became the Oklahoma State mascot ("today millions cheer").
  - Titles end in an emoji. Thumbnails: one huge word ("NO MERCY", "DEATH", "MILLIONAIRE") over a character close-up.

## What he's explaining (concept)
- The style is "flat 2D characters + a camera that moves like it is in a 3D world" (1:28-1:52). His claim: "It's not the drawings. It's the camera." Copies fail because "the camera is dead".
- The trick is to take the camera away from the AI by giving it timed keyframes ("pins"). Each clip covers exactly one camera move, the characters are locked with turnaround sheets, and code then fixes the timing.
- The proof is a side-by-side, shot-for-shot 105 s rebuild of a Zelva short (0:00-0:20, 7:52-8:04). He admits it isn't perfect: some moves are slower and a couple of shots are wrong.
- After that he made an original 30 s story from text only, the Japanese soldier who held out in the jungle for 29 years (6:47-7:20).

## Failures (2:00-3:10)
1. Prompting a video model alone ("Make this video in the Zelva style", Google AI): about $30, with wobbly faces, random characters and random camera.
2. Blender via Claude Code: "build the whole farm in Blender, with code", producing farm_scene.py (412 lines) rendered with `blender -b -P farm_scene.py` (2,532 frames). The camera was perfect, but the characters looked like skeletons and the legs clipped through the body. Renders took 22-37 min per frame.
3. A Blender 3D world plus 2D characters drawn in code (ctx.bezierCurveTo): "not bad, better", but it looked cheap next to Zelva.
4. Pins made from the wrong Zelva short, so the angles were wrong. Running total: days of work, about $30 wasted, 4 failed methods.
- The breakthrough came from Twitter chatter about "giving a video model keyframes". He says the setup, the fixes and the timing code were built with Claude.

## Setup / pipeline as shown
Step 0 - Kie AI (3:27-4:12)
- One account and one pay-as-you-go wallet. On screen: "credits never expire", about half the price of elsewhere (vs Higgsfield).
- Models: Nano Banana (images), MiniMax H3 (video), ElevenLabs (voice).
- The API key goes in one file. Claude Code prompt: "save my Kie API key to ~/.config/kie/key". Claude ran install -m 600 /dev/stdin ~/.config/kie/key ("saved. Only this computer can read it.").
- Claude then sends the prompts, waits for results, downloads them and files them into folders. The working dir shown is ~/zelva-pete.

Step 1 - Pins (4:14-4:33)
- "A pin = a picture at an exact second" (timeline at 0-10 s).
- Claude grabs the key moments from the reference video and sends each to Nano Banana 2.1 with the prompt "Redraw this exact frame, clean, and remove the captions". About 2 cents per image.

Step 2 - Character sheets (4:34-4:43)
- One sheet per main character: front, side, three-quarter and back, on a white background, so that "same boy, every angle" holds while the camera goes around him.

Step 3 - One clip per camera move (4:44-5:20)
- Model: MiniMax H3 on Kie, with up to 9 pictures (pins plus character sheets). The example at 4:56 uses 6 pins at 0.00 / 0.90 / 3.40 / 4.50 / 5.40 / 6.30 s plus 3 sheets. "Each picture gets its second." H3 draws the motion in between.
- Rule: 1 camera move = 1 clip. A flight from the dead father to the boy to the grandpa is one clip with 5 pins.
- Prompt file pB.txt (read at 5:06-5:10):
  subject_definitions:
  <Picture 1> is the first frame of [Shot 1] at 0.00 seconds: wide shot at dusk, the bearded farmer in white shirt and orange suspenders stands in front of his dark wooden farmhouse porch, arms flung out as he is hit.
  <Picture 2> is a keyframe of [Shot 1] at 0.90 seconds: the camera is low on the ground; the farmer lies dead on his back in the foreground; tiny in the background, his son stands on the porch.
  <Picture 3> ... at 3.40 seconds: close-up of the son on the dark porch, terrified and crying, blue eyes wide.
  <Picture 4> ... at 4.50 seconds: the camera has drifted right: the old neighbour in a straw hat leans in holding an old revolver low.
  <Picture 5> ... at 5.40 seconds: the old neighbour is down on one knee in front of the boy, presenting the revolver.
  <Subject 1> the son: <Picture 7> is a character sheet, not a frame.
  summary: One unbroken camera move: the father is shot and falls, the camera glides low over his body to the porch and pushes all the way in to his crying son, then drifts right as the old neighbour arrives, kneels and offers the revolver.
  detailed_description: [Shot 1] The shot begins from <Picture 1>. At 00:00.10 <Subject 2> jerks back and falls. The camera drops low and swoops forward over him, reaching <Picture 2 ...
- First result: 10 s ("I genuinely cried").
- Verified 2026-12-02 against Kie and MiniMax docs:
  - minimax-h3/reference-to-video takes at most 9 reference images, 3 videos and 3 audio clips, a prompt of up to 7,000 characters and a duration of 4-15 s. The first 5 reference images are free.
  - First/last-frame keyframes are a separate mode and can't be mixed with references.
  - So his "pins at exact seconds" are timing claims in the prompt text, not a hard API constraint. That is why they land early or late.

Step 4 - Retime with code (5:22-5:39)
- H3 hits every pin about 0.2-0.3 s early or late, which reads as wrong in a video that cuts every 2 s.
- Claude prompt "make every pin land on Zelva's exact second" produced autoretime.py (164 lines). `python3 autoretime.py clips/B.mp4` reported "found 6 / 6 pins inside the clip", then "stretch x1.08, squeeze x0.93, stretch x1.05" and "Every pin now lands on its second".

Step 5 - Voice + captions (5:39-5:43)
- Voice from ElevenLabs via Kie. Yellow captions timed word by word.

## What broke and the fixes (5:44-6:38)
1. Blur: the retimer blended frames, which smeared everything. `python3 measure_motion.py ours.mp4 zelva.mp4` (optical flow, frame by frame) gave "zelva 1.00, ours 0.75", so ours moved about 25% less. Fix: never blend frames; use the real frames.
2. Wrong order: the targets broke before the gun fired. Added to the prompt: "Cause and effect: the muzzle FLASH comes first, THEN the target breaks", and pinned the exact moment of the shot.
3. Floaty or dead characters (the laughing fat man): use way more pins, one every 0.5 s in action scenes.
4. Lip sync: give H3 the voice clip as an audio reference ("free"), and the mouth matches.
5. Ran out of credits at clip 14/27 and had to top up.
- Tip (6:38-6:47): don't ask Claude "does it look good?". Measure sharpness (0.92), motion (100%) and timing (±0.04 s). "You can't fix an opinion. You can fix a number." This is the same line as the Mr omi tutorial.

## Original story with no reference (6:47-7:20)
- `/zelva-style-story` with "make a 30 second story about the soldier who fought for 29 years" produced Skill(zelva-style-story) "text only, no reference frames", writing the script and the shot list.
- Outputs: sheets, keys, clips, cut.
- v1 was "AI SLOP": nice pictures, but the camera just sat there.
- v2 used Zelva's 5 camera rules (4 shown): (1) a new angle every 2 seconds, (2) push right into the eyes, (3) shot from straight above, (4) shot over the shoulder, plus pans between scenes.
- Costs on screen (7:20-7:28):

| | Failed tests | Full 105 s rebuild | 30 s story |
|---|---|---|---|
| Pins + character sheets | - | ~$3 | ~$1 |
| H3 video | - | ~$6 | ~$2.50 |
| Voice | - | - | ~$0.06 |
| Total | $30 | ~$9 | ~$3.50 |

  About 10 cents per second of video. The spoken "$35" is a mishearing; the screen says ~$3.50.

## Skill / CTA (7:28-8:56)
- One skill file: your story, then it writes the shots, makes the pins and characters, shows them once for approval, then makes the whole video.
- Skool community (free) with a Claude Code setup guide. He asks for comments to improve the skill, then pitches "1,000,000 subscribers".

## The tutorial's own edit (packaging, not the style)
- 16:9, all motion graphics: green / white / black cards, emoji tiles, a dark karaoke caption pill at the bottom with green active words.
- Side-by-side 9:16 phones labelled "ZELVA STUDIO" / "MINE".
- 78 hard changes at 0.3 (one every 6.9 s), 165 at 0.15 (one every 3.2 s), 3.48 words/s.
- The terminal panes are styled reconstructions with uniform fonts and no real scrollback, so treat the code as described, not proven.

## New vs prior cards
- inked-3d-world-2d-characters (Mr omi, Ricks Clips):
  - Same goal (2D characters, 3D camera) and the same "measure, don't opine" QA.
  - Opposite route. Mr omi codes the world (three.js + Remotion); this one GENERATES the motion with an AI video model locked by timed pins plus turnarounds.
  - New here: the pin method, the timed-reference prompt grammar, the pin retimer and the audio-reference lip sync.
  - Note that Blender/code was his FAILED route, while HIW's code route already shipped the whale short.
- rover-explains-2d-cartoon-lore: 16:9 puppet long-form with hard cuts. Not related beyond the 2D look.
- continuous-world-documentary-edit: shares "one camera move = one unit", but that card is a motion-graphics world while this is AI character animation.
- reference-style-transfer: overlaps on measuring a reference into rules. New here is the per-shot pin extraction plus a retime against the reference's exact seconds.

## Takeaways
- HIW Studio: an AI route trial. Build HIW Human + Ancient Brain turnarounds, then make one 10 s camera move with 5-6 pins, the timed prompt and the VO as an audio reference. Retime with real frames only and score motion, timing and sharpness against the code route. Do not copy a Zelva short.
- Hidden History: Zelva's format (a true obscure story, about 100 s, a twist ending, a one-word thumbnail) is a direct fit for "cinematic African hidden history". Its stills-to-video pipeline could take the pin method.
- Remotion Hub: only the yellow word-timed captions, if they aren't already there.
- Cinematic AI Production (empty) is the natural long-term owner of "pins + sheets + retimer" as a technique, but it isn't stood up, so this isn't routed there now.

## Gaps / premise problems
- He isn't proven: 106 subs, and his 30 s original was not found posted. The 2.8M is Zelva's.
- The skill file is behind a Skool sign-up and was not opened. We never enter credentials.
- Kie needs a paid account plus an API key; buying it is SystemLab's call.
- The Zelva audio and narration pace weren't measured; only the video-only stream was downloaded.
- Zelva is 2 weeks old. 14 shorts is a small sample, with 5 under 130k.
