## Zelva-style "2D world, 3D camera" shorts made with an AI video model and timed keyframe pins (Claude + Kie AI + MiniMax H3) - https://youtu.be/CmMBSm2IFF4

Measured      Tutorial: 8:56, MIRFAN Studios (106 subs), posted 2026-12-02, 1,679 views on day 0. The views he shows are the REFERENCE channel's, not his: Zelva Studio has 33.6k subs, 14 shorts since 2026-11-17, median of all 14 about 566k, top 2.83M ("Why Millions Cheer A Real Killer", 105.5 s, 720x1280, 24 fps). That short has only 16 hard cuts (first at 2.8 s). The framing still changes about every 2 s, mostly through camera moves inside continuous clips. His own 30 s original has no public numbers.
What it does  Claude Code talks to the Kie AI API. (1) Nano Banana 2.1 redraws each key frame clean ("pins", about 2 cents each). (2) Turnaround sheets show each character front, side, 3/4 and back on white. (3) MiniMax H3 reference-to-video makes one clip per camera move from up to 9 images, with each pin's second written into the prompt. (4) A Python retimer stretches or squeezes each span so the pins land on their exact seconds, using real frames and no blending. (5) Voice plus yellow captions timed word by word. All of it is packed into a `/zelva-style-story` skill.

Steal
- Pins + turnarounds + timed-prompt clip as a NEW AI route in HIW Studio, beside the code-only route (whale short). Test one 10 s camera move with the HIW Human + Ancient Brain sheets.
- The H3 prompt layout (seen at 5:06-5:10): `subject_definitions` with `<Picture N> is a keyframe of [Shot 1] at X.XX seconds: <framing + action>`, then `<Subject N>` = character sheet, then a one-line `summary` of the single camera move, then a `detailed_description` with timestamps.
- Fixes in numbers: one pin every 0.5 s in action beats; put cause before effect in the prompt and pin the moment of impact; pass the VO as the H3 audio reference for lip sync; never blend frames when retiming.
- QA by measurement (sharpness 0.92, motion vs reference via optical flow, timing ±0.04 s), not "does it look good". This matches our numeric-rubric rule.
- Zelva's format for Hidden History: a true, little-known story in about 100 s that ends on a "today millions..." twist.

Ignore
- Zelva's characters, frames and stories. He rebuilt their short shot for shot; that's practice only and can't be posted.
- Skool skill file. It sits behind a sign-up, it's unverified, and the terminal screens in the video are styled mockups.
- Blender or code-drawn character routes. These are his failed attempts 2 and 3 (some frames took 37 min to render).
- His green-card tutorial edit (karaoke caption bar, emoji tiles). That's packaging for a tutorial, not the style.

Verdict       adopt with changes (build-check: worth testing)
Destination   HIW Studio (AI pin route test) + Hidden History (format fit); Remotion Hub only for captions
Cost          On screen: a full 105 s rebuild was about $9 ($3 images, $6 video) and his 30 s original about $3.50 (spoken "$35" is a caption mishearing), so roughly 10 cents per second. Learning it cost him $30+ on failed tests. It needs a Kie account, API key and credits, which is SystemLab's call to buy.
Risk          Pins are prompt text, not hard constraints. H3 reference mode takes at most 9 images and 4-15 s clips, so timing drifts and characters wobble. The style is 2 weeks old and the method was just given away free, so copies will flood fast. Our edge has to be our own characters and stories, not the look.

Full breakdown: runs/zelva-claude-shorts-skill/BREAKDOWN.md

Update 2026-12-02: owner ruled skip Kie/MIRFAN route (our system covers it); the style was studied from the source channel instead - see idea-bank/zelva-studio-style-rulebook.md
