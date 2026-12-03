## Claude-built "2D cartoon characters in an inked 3D world" shorts (three.js + Remotion) - https://youtu.be/OtbLL6OBNE4
Measured 11:52 tutorial, 9 chapters; 1.19M views (his best, channel 19.2k subs, 11 videos). The method copies Ricks Clips (not his channel): 195k subs, 153 shorts, last-30 median 9.35M, top 35.0M, 65 s each. His own short "Bridge That Fell for a Song" has no public numbers.
What it does Claude downloads 20 reference shorts, measures them frame by frame at 30 fps (contact sheets, camera-speed tracking, colour stats) and writes a numeric style bible. It then builds the short in code: flat 2D bean-head cards lit inside a painted three.js world with an ink-outline pass, rendered through Remotion. A team of 12 agents (7 measure, 4 rebuild in separate sandboxes, 1 sound) closes the gap to the reference against a 0-10 verifier score.
Steal
- Reference measurement: contact sheets of 60 f / 2 s, phase-correlation camera speed and luma/sat stats, added to HIW `style:extract` so source.md holds numbers, not adjectives
- Camera grammar as Remotion presets for the existing SVG puppets: 18-40 f smootherstep glides, a creeping push-in on every hold, 7 f decaying impact kicks, follow-the-object transitions instead of hard cuts
- Lighting follows the story: warm grade for the setup, night-blue on HIW's "ancient brain" explanation beat
- Script beats: a paradox hook in sentence 1, a fixed pivot phrase into the mechanism, an ironic last line, about 3.7 words/s
- Before any render: a stills check, then a side-by-side verifier scoring each area 0-10
- A 5 s "HIW in 3D" test with @remotion/three: Human/Brain puppets as lit billboard cards in a Kenney CC0 low-poly scene with an ink pass
Ignore
- Ricks Clips bean-heads, frames and look 1:1 - their brand; take the style, not the property
- 10 h / 12-agent look-match per video - it's a once-per-style cost, not per-video
- One-word captions and synthesized march score - HIW has its own captions/audio path
- His realistic-3D Blender teaser - a different method, a separate tutorial
Verdict adopt with changes
Destination   HIW Studio (camera presets, story-driven lighting, measured style:extract, "HIW in 3D" 5s test) + Remotion Hub (camera glide/push-in/impact-shake as reusable templates)
Cost Camera presets + lighting-per-beat: about a day of HIW engine work. A 3D world layer: several days for the engine, plus a 5-10 h agent look-match per new style (Opus-tier token bill not stated; expect it to be significant). Per video after that: unknown, likely a few hours.
Risk Even the method's author only reached 5-7/10 against the reference after 10 h, and a free skill was just handed to 1.19M viewers. Done half-way, it reads as "cheap copy" in a fast-crowding style; prove it on a 5 s test before committing.

Full breakdown: runs/anim-OtbLL6OBNE4/BREAKDOWN.md (box copy /workspace/idealab/anim-OtbLL6OBNE4/).

Test 2026-11-29 (10 s, not 5) built: remotion-projects/motion-lab/src/hiw3d/Hiw3dTest.tsx, comp HIW3D-Test, out/hiw3d/HIW3D-Test-10s.mp4 (1080x1920, 300 f, silent, 41 s render on CPU). HIW Human (caveman) + Ancient Brain rasterised per frame onto billboard cards in a code-only low-poly savanna (no Kenney download), ink hull outline, toon light, fog, golden hour -> night-blue + campfire key at the "you see" beat, glide/creep/impact-kick/4 deg roll camera. Not done: DOF, painted textures beyond the ground, VO/sound, side-by-side score vs reference. Owner verdict pending.

Full Short 2026-11-29: "Oregon's Plan to Blow Up a Whale" (1970 Florence exploding whale), 65.5 s, made end to end in the style with original characters: remotion-projects/motion-lab/src/whale/ (Whale.tsx, people.ts, kit.tsx), docs + sources in motion-lab/production/exploding-whale/, video out/whale/whale-short-v1.mp4. ElevenLabs Brian VO with character timestamps drives every beat; 24 camera keys, one hidden cut under the detonation flash; light: noon -> dusty -> night-blue at "You see" -> sunset. Build time about one session; render 1080x1920 ~8 min on CPU. Proves the style is producible here; not yet proven: audience response, the reference's DOF/texture density, a second story reusing the kit.
