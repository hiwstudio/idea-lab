## Zelva Studio style rulebook - "2D ink characters, 3D camera" story Shorts - https://www.youtube.com/@ZelvaStudio

Measured      4 shorts read at 0.5 s. Sources: TeyquR714aM (2.83M), J7AQB3W_VWY (2.22M), vak4Wii5u54 (702k, the median-ish one) and nS2rfO9gUKY (96k, the newest).
              - Length: 90-106 s, 720x1280.
              - True single-frame cuts: 0.04-0.13/s (4-14 per short).
              - Big framing jumps: one every 2.4-3.8 s. Counted by eye, a new composition lands about every 1.3-2 s.
              - Narration: 2.5-2.75 words/s, 5-9 words per sentence, male baritone (F0 ~120 Hz).
              - Loudness: -15.5 to -17.7 LUFS, LRA 2.6-3.9. Music bed about 9-11 dB under the voice.
What it does  Each short is one continuous painted world. The camera never stops: half of all moving time is a push-in. The framing changes through fast 4-6-frame whip-pushes, swings that follow an object, and dolly-throughs, not through cuts. Hard cuts are kept for time-jump montages and shock inserts. Thick-ink 2D characters sit in a 3-layer depth scene with blurred foregrounds, and the light changes colour with the moral beat. The narration is a present-tense true story, with short captions in mustard yellow.

Steal (HIW Studio / Remotion, no new tools)
- Transition = camera move: a 0.15-0.25 s ease-in-out whip-push with motion blur from framing A to B in the same world. Hard cuts only for montage (0.3-0.5 s each) or a shock insert.
- A camera that never sits still: creep +3-8%/s on every hold, push to the eyes (ECU) on emotional lines, pull-out for reveals and endings.
- A shot menu per story: OTS with a blurred shoulder for power, top-down for geography, low angle for threat, follow-the-object pan (gun -> target).
- 3 depth layers with DOF on the foreground, a rack focus on key objects, and parallax during moves.
- Palette by beat: warm gold = kindness/hope, moonlit blue = threat/loneliness, teal dark = trapped, bloom/flare on the release moment.
- Captions 1-4 words, mustard yellow (~#DCA90F), bold rounded sans, thin dark edge, centred at 76-82% height, cap height ~3% of frame.
- Script: open on a present-tense action image; stakes by line 3; counters ("Two down, four to go", "Day six"); 1-2 short quoted lines; end on a reversal.

Ignore
- Their characters, their hot-pink skin signature and the in-world "Zelva" logos. Those are their brand.
- Their story scripts. The history is public, their wording is not; write our own from sources.
- The AI-video look and the MIRFAN/Kie route. Owner ruling 2026-12-02: our own system already covers it.

Verdict       adopt with changes
Destination   HIW Studio (camera/transition/depth/palette presets on the existing three.js + Remotion route) + Remotion Hub (whip-push, creep, rack-focus and caption templates) + Hidden History (true-story 90-105 s format, title/thumbnail pattern)
Cost          Camera and transition presets plus the caption spec are about 1-2 days of engine work in the whale-short kit. Each story after that is the same cost as the whale short.
Risk          The style is 2 weeks old and widely copied. Its pull is the never-still camera plus true twist stories, not the look. If we copy their palette and character signature we read as a knock-off; if we copy only the camera grammar, we don't.

Full shot logs: runs/zelva-studio-style/BREAKDOWN.md. Earlier MIRFAN card: idea-bank/zelva-claude-shorts-skill.md

---
## Rules in detail (numbers from the 4 shorts)

### Pacing
| short | dur | true cuts | big framing jumps | narration wps | sentences | mean words/sentence |
|---|---|---|---|---|---|---|
| TeyquR714aM | 105.5 | 14 (0.13/s) | 42 (every 2.5 s) | 2.74 | 40 | 7.2 |
| J7AQB3W_VWY | 90.5 | 4 (0.04/s) | 37 (every 2.4 s) | 2.65 | 31 | 7.7 |
| vak4Wii5u54 | 105.1 | 11 (0.10/s) | 28 (every 3.8 s) | 2.73 | 31 | 9.1 |
| nS2rfO9gUKY | 91.0 | 7 (0.08/s) | 25 (every 3.6 s) | 2.50 | 43 | 5.2 |

- Hook (0-10 s): a new composition about every 1.3-1.5 s by eye in the two top shorts. The body runs about every 2 s. The last 10 s are slower and end on a pull-out or a held wide.
- No end card and no subscribe ask. The final line lands over the last moving shot.

### Camera (optical-flow share of moving 0.5 s windows)
- Push-in 43-51%, pull-out 22-39%, drift 5-8%, pan 1-5%, tilt/crane 1-4%. Complex moves (orbit/arc/parallax) are 7-15%.
- Push-ins land on the emotional line: "The boy is scared", "believe his eyes", "she wants to die".
- ECU on the eyes about 2-4x per short (the Sultan's eyes, the neighbour's curse, the mother's eye).
- Top-down 1-4x per short, always for geography: the pit, the SOS in the pond, the cans, the plane over the forest, the funeral.
- OTS with a blurred foreground about 5-8x per short, for confrontation.
- Signature moves:
  - Whip-push to a new subject in 4-6 frames (J7 4.9-5.6 s: over the old man's shoulder straight to the Sultan).
  - Follow the gun past the shooter's arm to reveal the target (Teyqu 2.0-2.8 s).
  - Crane up a mine shaft to the sky (vak 4.5-5.5 s).
  - Dolly through the coil of an air hose into the shaft (vak 60-61 s).
  - POV following a sound along a tunnel (vak 69-70.5 s).
  - Rack focus from a foreground object to a face (nS2 12.5-13.5 s).
  - Muzzle push into the lens with defocus (Teyqu 16.5 s).

### Transitions
- Most framing changes happen inside continuous generated shots, moved by the camera.
- True cuts: time-passage montages (Teyqu 25.8-27.6 s, 5 cuts at about 0.35 s: dusk/day/night "every day for years"), a scene jump to a new place or time ("Years later", "Back home in Italy"), and the twist reveal (Teyqu 91 s, the stadium).
- A white flash for a storm or lightning (vak 10 s). Muzzle flashes cover the impact frames.

### Light and palette by beat
- Teyqu: dusk orange (murder) -> night blue porch (fear) -> day blue (growing up) -> night (hunt) -> sunset ride -> warm saloon (showdown) -> stadium night blue + flare (today).
- J7: moonlit royal blue court = danger; golden kennel with god rays = kindness; the reversal plays in blue with warm faces.
- vak: teal dark underwater = trapped vs sun-bleached red desert = hope. "He sees the sky" is a bloom/flare.
- nS2: low warm sun on snow (day survival) vs blue night (alone).
- Saturation stays high (mean S 80-180). Value drops hard on the trapped/despair beats (vak V 37-52).

### Depth and FX
- 3 layers: a blurred foreground (shoulder, hand, gun, object), a sharp character, and a painted background with haze. Parallax on every move.
- FX: muzzle flash bloom, gun smoke puffs, dust behind horses or trains, breath vapour, falling snow, rain, god rays, lens flare (stadium lights, sunrise), underwater bubbles and caustics, dark-red blood blots, lightning flash.

### Characters
- Thick black ink outline, heavier on the silhouette. Cross-hatch wrinkle lines on faces and clothes. Flat cel colour with 1-2 shade tones and a rim light.
- Big heads, big noses and moustaches, round wide eyes with small pupils. Expressions are pushed hard: tears, gritted teeth, manic grins.
- Body movement is small (breathing, blinks, mouth, one gesture) because the camera supplies the motion. Big action is kept for the climax beats.
- One consistent hero per story, shown at 8-10 different framings.

### Captions
- 1-4 words per caption, phrase-chunked and synced to the voice.
- Mustard yellow (rgb ~195-232 / 156-193 / 15-71), bold rounded geometric sans, thin dark edge.
- Centred at 76-82% height, about 30-35% of frame width per word group.
- A date/location title in white sans on establishing shots ("Northern Canada 1963", typed on).

### Audio
- Male baritone narrator, calm and deliberate, at 2.5-2.75 wps with about 25-35 pauses over 0.4 s per short.
- A music bed sits about 9-11 dB under the voice the whole time. Mix is -16 LUFS ±1, very compressed (LRA <4).
- (SFX hits were not measured by ear; see gaps.)

### Script
- Present tense throughout. Line 1 is a concrete action image: "Six men ride up to the farm and shoot a man dead.", "He taps on the rock...", "She squeezes a tiny bit of toothpaste onto her tongue." Line 2 or 3 gives the stakes.
- Beats are stamped with counters or day numbers. There are 1-3 short quoted lines ("Go home, kid!", "What did you do to my dogs?").
- 31-43 sentences, and 9-21 of them are 4 words or fewer, used as punches.
- Ending is a reversal or moral. The "Today, millions..." twist is ONE variant (1 of 4). The others end on a moral line (J7), a cheeky quote ("I'm going back to the mine!") or a survival line.

### Titles and thumbnails (all 14 shorts)
- Titles are 4-9 words with one emoji at the end, using a paradox or superlative: "He Paid To Feed His Killers 🤔", "She Ate Toothpaste for 39 Days 😨". 12 of 14 start with He/She/They/How/Why.
- Thumbnails: one huge 1-3 word headline (NO MERCY, DEATH, MILLIONAIRE, TAKE ME HOSTAGE, TRUE LOVE) over a character close-up.

### Map to our system (no Kie, nothing bought)
- HIW Studio, three.js + Remotion route from the whale short:
  - Camera keys as presets: whip-push (4-6 f, ease-in-out, plus motion blur), creep (+3-8%/s), eye-push, pull-out reveal, follow-object pan, crane, dolly-through.
  - Billboard puppets in a lit low-poly or painted world with a DOF pass and a light-colour track per beat.
  - Keep HIW's own characters and palette.
- Remotion Hub: templates for the whip-push transition, creep-on-hold, rack focus, the yellow word-chunk caption component, the typed date/location title, and a flare/bloom on the release beat.
- Hidden History: the format (true obscure story, 90-105 s, present-tense action hook, counters, reversal ending, emoji title, one-word thumbnail) on African history. The camera grammar above applies to its stills-to-video pipeline.
