# Drag-call clips

Status        live — last revised 2026-08-18
Sources       https://youtube.com/@wheelsyoutube · https://youtube.com/@carzclinic · idea-bank/drag-source-scorecard.md
Decisions     2026-08-09 (Wheels, twice) · 2026-08-14 (clip-with-POV fork) · 2026-08-14 (Cars Clinic) · 2026-08-18 (source watch)

## Wheels drag-race format — https://youtube.com/@wheelsyoutube

Measured      top long 0.01 cuts/sec · median shot 53.6s · first cut 51.4s · 175s · 3.2M views
              top Short 0 cuts · 25s · 60M views · 1.39M subs
What it does  Two named machines line up at a strip. Camera stays. No host, timer, result card, logo or music. Views follow the tribal collision in the title, not the car and not the edit.

Steal
- Title is the product: `Name A vs Name B`, opposing tribes only. EV/Cybertruck vs V8 did 204k–920k; same-tribe Hellcat pairings did 55k–92k.
- Cut every long into Shorts. 26% of uploads (Shorts) carry 82% of views.
- Bias the calendar to bikes. Four biggest videos ever are superbikes; only 11 of 120 longs are bikes.
- Run Built vs Bought as a named series.

Ignore
- Adding vibe, graphics, countdown, host — the 60M Short is one handheld zoom-out.
- Copying the car catalogue. Cars are volume. Bikes are the money.
- Treating 12–20 min videos as the format. Most longs are 90–180s.

## Clip-with-POV fork (chosen 2026-08-14)

What it does  A licensed launch plus a call you can be wrong about. Open with the claim, let the race play mostly raw, prove or eat the call with one number or one thing on screen. YouTube's own allowed example: a sports replay where you explain the move that decided it.

Steal
- One call per video, written before the cut. If you cannot name it, skip the clip.
- Engines extract and reframe only. They do not write the VO.
- New channel. Not Recap Lab.
- Scout motorcycle-drag sources on unclipped bike minutes. Wheels bike gold is already self-clipped.

Ignore
- Hype VO, countdowns, music beds.
- Shorts-only money model. Shorts acquire. Long-form or a car/bike sponsor pays.
- A face unless you want one. The call is enough.

## Cars Clinic add-on — https://youtube.com/@carzclinic

Measured      top Short 0.52 cuts/sec · 33s · 7.4M · 167k subs · 615 Shorts / 6 longs
What it does  A 4-item opinion list over scraped B-roll. The useful mechanic is naming the cheat code on the car (missing headlight = turbo, laptop in a Civic).

Steal
- Sleeper-tell: arrow the slicks, missing light, bumper delete, laptop. Speak what it means.
- Verdict-first titles as a second shape: `Don't line up against this Civic.`
- One weekly 4-call compilation as the long-form.

Ignore
- The listicle factory, karaoke captions, emoji titles, 0.5 cuts/sec montage, their subject mix, 99% Shorts as a money plan.

## AI driver-reaction insert (ChatGPT share 6a960bfa, "Car Channel Concept")

What it does  Take other creators' POV drag/driving clips, cut in a short (1-3s) AI-generated shot of a driver's body reacting (hands tighten, head snap, seat pushed back) synced to engine sound, before/inside the real footage. Pitched as a new channel identity.

Steal
- The sound-synced reaction beat (throttle → hand tightens → launch sound → body pushed back) is a real technique — worth testing as an occasional cold-open on drag-call-clips itself, not a new channel.

Ignore
- The whole format as a channel identity. Same AI insert shape on every video is exactly the "interchangeable template video" the 2026-08-14 decision already flagged as the channel-killer — worse than commentary because there's no per-video variation at all, not even a spoken call.
- Sourcing "POV driving videos" broadly with no license/permission plan. Same reused-content blocker the Wheels line already hit, now unscoped even to drag racing.
- Treating this as a new channel/brand. drag-call-clips already owns this space with a locked product and a decided differentiator (the falsifiable call).

### Format locked 2026-09-01 (proven on a real cut, Ferrari 488 Pista POV D1d4tEZNoR0)

Working structure, operator-approved after 6 variants:
- Start INSIDE the action (source 0:26), never at the source's own start.
- 0:00-0:03 clean full frame.
- 0:03-0:09 zoomed dash-gauge fills the whole RIGHT HALF as an overlay — main video never
  cropped or resized (see KB: for-a-split-screen-zoom-on-pov-footage-overlay-a-half-width-).
  Shows the speed climbing; that climb IS the hook.
- 2 AI driver cutaways, ~3s and ~2.3s, placed at measured acceleration pulls, using
  different phases of ONE 6.5s generation so they don't read as a repeat.
- AI clips are picture-only; source audio runs unbroken start to finish. Output duration
  must equal source-window duration to the millisecond.

Assets: helmet #1 (matte black, chrome-red mirrored visor, red circuit lines, carbon jaw)
is the channel's face — no human face ever shown. Driver = normal build, short sleeves.
Stills: openai/gpt-5.4-image-2. Motion: minimax/hailuo-3 (gen_video_hailuo.py).
Insert points found by per-second RMS, not by eye.

### Packaging method (proven 2026-09-01)

Titles/captions/thumbnails come from the SOURCE video's comment section, not invented.
Pull with `yt-dlp --write-comments --skip-download --extractor-args
"youtube:comment_sort=top;max_comments=200"`, then find the recurring DISAGREEMENT.
On Boldpilot's 488 Pista run (237k views) the top two comments were both critical and
#2 attacked his technique — so the debate is "skill or getting away with it", which is
exactly the falsifiable call this format is built on.

Thumbnail pipeline (locked): real frame -> crop 16:9 -> img2img enhance the BASE ONLY
-> composite arrow + Impact type in PIL -> blur plates LAST -> check at 168x94.
Chosen asset: runs/car-channel-test/thumb_v4_viral.jpg — overtaken car looming right,
oncoming van head-on left, red arrow on the van, "SKILL OR LUCK?".
Thumbnail text must NOT restate the title. Title locked for this cut:
"The Ferrari Run Everyone Argued About" — never "Skill Or Luck?".
Full upload package: runs/car-channel-test/PACKAGING.md

Verify before dramatising: the oncoming van is real (source t=70, passes at t=70.6,
~2s after the overtake). Compressing a real sequence is fine; staging danger that never
happened is not.

Verdict       CORRECTED 2026-08-31 — adopt as a separate long-form format, not a Shorts template
Destination   New long-form format, possibly landing in the same channel as drag-call-clips once both are proven — user's call, not decided here
Note          My "interchangeable template" objection assumed this competed with drag-call-clips' Shorts format. It doesn't: user wants a normal-length long-form video, AI-inserts-as-cold-open/beat structure judged per video, not a Shorts factory. Sourcing/rights question is still open and still the real risk — resolve per source before publishing, same as the Wheels line.

## Locked product

A new clip channel. Each video is one licensed drag launch plus a falsifiable call. Title is a tribal collision, sometimes led by the verdict. If the reason is on the car, point at it.

Verdict       adopt with changes
Destination   Channel Workspace (new channel + source scorecard) + Viral Clip Engine / Clipinn
Cost          Watch the race, write the call, record 15–25s of argument, then cut. Plus scout 2–3 motorcycle-drag sources before the first upload.
Risk          A template that says "commentary" on every video. That is the channel-killer.

Next          Two wells look real after watching: Rickey Gadson (strip pairings, ET board) and DRAG V TWIN (Harley vs Hayabusa). Midwest is the exact shot with almost no inventory. JoeSTi is helmet-cam highway, not a sideline well — do not ask first. No Channel Workspace folder until Gadson or V-Twin says yes.
