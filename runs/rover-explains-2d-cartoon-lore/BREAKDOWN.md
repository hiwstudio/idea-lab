# Rover Explains (@roverexplainsthings) - breakdown

Source measurement on 2026-11-26 (America/Guatemala, UTC-6). Channel was not already in decisions.md or idea-bank/INDEX.md. Frames were read (thumbnails, YouTube storyboards, and ffmpeg extracts from 360p downloads). Auto-subs used for wording and word-rate (no official captions; faster-whisper not required).

## Channel numbers (yt-dlp, 2026-11-26)

- Name: Rover Explains
- Handle: @roverexplainsthings
- Channel ID: UCGkq4FXex_Rmvdj4dJK1oaA
- URL: https://www.youtube.com/@roverexplainsthings
- Subscribers: 15,700 (yt-dlp `channel_follower_count`)
- Description: "i explain things"
- Uploads: 2 videos. No Shorts tab, no playlists tab, no streams tab (yt-dlp errors: those tabs do not exist). Uploads playlist UUGkq4FXex_Rmvdj4dJK1oaA also contains exactly these 2.
- Channel join / created date: not exposed on the About tab via yt-dlp. First public upload is the start date we can prove.

Videos (times converted from yt-dlp UTC timestamps to America/Guatemala, UTC-6):

| id | title | duration | uploaded (GT) | views | likes | comments |
|---|---|---|---|---|---|---|
| ZfffqOOlLAY | The ENTIRE History Of DOCTOR DOOM | 1435s (23:55) | 2026-11-16 01:45 AM GT | 1,394,483 | 13,874 | 632 |
| 85cQ-wboBqg | Why Magneto HATES Humans | 1686s (28:06) | 2026-11-22 09:33 AM GT | 64,275 | 1,212 | 154 |

- Start date (first public upload): 2026-11-16 01:45 AM America/Guatemala
- Upload count: 2
- Both videos fall inside the last 30 days, so last-30 median = overall median
- Median views (midpoint of n=2): 729,379
- Top views: 1,394,483 (Doctor Doom)
- Outlier: Doom is about 22x Magneto. Doom's description explicitly packages the video as "Everything you need to know about Doctor Doom before he arrives in the MCU, played by Robert Downey Jr., in Avengers: Doomsday. Explained in 24 minutes." Magneto has no equivalent event hook and was only 4 days old at measurement, so the gap is not a clean format failure.
- Combined views: 1,458,758
- Like rate: Doom 0.99%; Magneto 1.89%
- Masters: 3840x2160, 24fps, av01+opus listed by yt-dlp. Category: Entertainment. No tags. Doom has 15 chapters; Magneto has none.
- Socials in descriptions (not audited): TikTok / Instagram / X @roverexplains
- Download note: the box IP was bot-checked / 429'd on media fetches. Videos were downloaded on GREATNESS with yt-dlp, no cookies, format 18 (360p h264+aac). Copies: `C:\Users\ALLTRON\idea-lab\runs\rover-explains\` and box `/workspace/idealab/rover/`.

## Format (frame-verified)

16:9 cinematic 2D cartoon, faceless. No host. A reusable puppet cast (stubby bodies, large simple heads, oval/dot eyes, thin dark-to-colored outlines, soft cel shading) acts in constructed rooms and landscapes with perspective and story-driven lighting (gold throne rooms, hellfire, winter streets, classrooms, space). Palette is saturated but scene-specific, not a single flat look.

This is not the Ricks Clips / Mr omi method (2D characters as cards inside an inked three.js world). It is a 2D puppet/explainer film. Character models stay consistent across hundreds of shots, which does not read as generative AI video. Tools are not disclosed. A faint cartoon-eyes bug appears on the thumbnails; it was not obvious in the 360p video frames.

Edit grammar (ffmpeg scene detect, threshold 0.3, same as watch.py):

- Doom: 674 cuts, 0.47 cuts/sec (4.7 per 10s), first cut 1.96s, median shot 1.88s, mean 2.13s, p90 3.21s, longest 12.25s, shortest 0.67s. Only 1 shot over 8s.
- Magneto: 760 cuts, 0.45 cuts/sec (4.5 per 10s), first cut 1.21s, median shot 1.71s, mean 2.22s, p90 3.96s, longest 12.71s, shortest 0.38s. 14 shots over 8s.

Primary language is hard cuts around every 2s, plus character acting and prop animation inside the shot (walks, gestures, metal-bending, holograms, portals). Slow camera moves show up on holds: the Doom open is a ~2s space shot with a throne graphic appearing over Earth; the Doom close is a long push-in on the empty throne; Magneto ends on a long held close-up with a small expression change. No burned-in dialogue captions.

Typography: sparse lowercase bold sans-serif labels with a thin curved arrow, used to introduce names and places (`doctor doom`, `magneto`, `victor`, `werner`, `Latveria`). Not a caption track. Thumbnails use the same language at poster scale: one loaded word + arrow (`broken` on the cracked mask; `killer` on Magneto pulling down a plane).

Sound: literary third-person VO, complete sentences, not jokey YouTuber delivery (voice itself was not auditioned; wording is from YouTube auto-subs). Music underscoring is constant (auto-subs mark `[music]` 145 times on Doom, 101 on Magneto). Word rate after stripping those tags: Doom 4,690 words / 3.27 words/s; Magneto 5,950 words / 3.53 words/s.

### Hook structure (first lines, auto-subs)

Doom opens at the peak, then asks the paradox, then rewinds:

> There is a throne at the center of the world. On it sits a man in a metal mask and a green cloak. His name is Doctor Doom. ... He could fix that with a single thought, but he hasn't. So why would a man with the power to [do] anything keep the one thing he hates the most? To answer that, we have to leave the throne. We have to go back a long way to a camp in the mountains and a boy named Victor.

Magneto is the same shape, in medias res then origin:

> A living island called Krakoa opens its gates to every mutant on earth. Far away, a man in a white cape and a silver helmet sits across from the envoys of the world's most powerful countries. He ... tells them you have new gods now. His name is Magneto. ... He was born Max Eisenhardt, a Jewish boy from Nuremberg. As a teenager, he survived Auschwitz.

On screen, the name label appears at the "His name is..." line. The first cut lands in the first 2s.

### Endings (frame-verified)

Doom: callback to "the machine" (circled figures on a page - the old mistake), callback to the opening (a tiny castle/throne sitting on Earth), a brief unmasked smile ("He did say so once. It was the best thing that had ever happened to him."), then a 10s-class hold and slow push-in on the empty Latverian throne: "Today the throne in Latveria is empty, but anybody who knows Doom doesn't expect it to stay that way." No subscribe bumper, no end slate.

Magneto: he walks a snowy village into a small synagogue, a night beat on "Magneto was right" painted on walls, then a long hold on older, un-helmeted Magneto: "And he was. But the last time anyone offered him the power to prove it, he said no." No end slate.

## Compared with HIW and the Ricks Clips card

HIW Studio already makes 2D Remotion explainers with Human + Ancient Brain puppets ("Ancient brain. Modern problems."). The prior card (`idea-bank/inked-3d-world-2d-characters.md`) was a Shorts method: measure a reference into numbers, then build flat 2D characters inside an inked three.js world, with camera glides, push-ins, impact shakes, and a ~3.7 words/s paradox-hook script.

What is new here, relative to that card:

- Long-form 16:9 (24-28 min) rather than ~65s vertical Shorts
- A hard-cut coverage rhythm (~0.45-0.47 cuts/sec, ~1.7-1.9s median) rather than glide-first camera grammar - though Rover still uses a push-in on the ending hold
- A full 2D illustrated world and puppet cast, not 2D cards in a 3D scene
- Peak-then-rewind biography structure, chaptered on the hit video
- Label+arrow typography and one-word thumbnail+arrow packaging
- An ending hold on a thesis image, with no subscribe card
- Topic is existing Marvel IP plus an MCU event hook - not an original evopsych idea

What HIW can take now: the long-form beat sheet, the typography template, the thumbnail type, the ~2s coverage rhythm mixed with a reserved ending push-in, and the reminder that a small puppet cast in cinematic rooms can carry 25 minutes. Word rate is already in the same band as the 3.7 words/s target from the previous card.

What to ignore: Marvel/MCU subject matter and packaging; copying the character designs; treating 25 min or a two-film-in-six-days cadence as a production target; replacing the already-proposed glide presets with hard cuts only.

## Verdict

Adopt with changes. Destination: HIW Studio + Remotion Hub. Nothing should be built in the lab. A comics-explainer clone channel is not recommended (IP risk, and it is not a listed brand). If HIW already has a long-form topic on the slate, this is the structure and graphic language to steal, not a new channel.

## Gaps and premise notes

- The incoming link had no instructions. Last run was an animation tutorial for HIW, so a style-reference read was the reasonable default. That was correct in kind (animated explainers) and wrong in form if anyone assumed another Shorts / inked-3D-world reference: this is long-form 16:9 2D puppet cinema.
- n=2, channel is 10 days old, one of the two videos is MCU-timed. Baseline reach is unproven.
- Voice was not auditioned; wording and word-rate come from auto-subs (occasional garbles, e.g. "power to anything").
- Tools, studio, and channel created-date were not disclosed in public metadata.
- TikTok / Instagram / X were not reviewed.
- Scene detect at threshold 0.3 can miss very soft moves and can count a large graphic pop as a cut. The ~2s median matches what the hook sheets show (frequent hard cuts), so the order of magnitude is solid.
- Box-side YouTube media fetches hit bot-check/429; GREATNESS download succeeded without signing in.

## Evidence on disk

- GREATNESS videos: `C:\Users\ALLTRON\idea-lab\runs\rover-explains\ZfffqOOlLAY.mp4` and `85cQ-wboBqg.mp4`
- Box workdir: `/workspace/idealab/rover/` (listing.csv, auto-subs, storyboards, contact sheets, measure/stats)
- This file: `runs/rover-explains-2d-cartoon-lore/BREAKDOWN.md`
- Card: `idea-bank/rover-explains-2d-cartoon-lore.md`
