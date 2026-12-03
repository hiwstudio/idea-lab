# BREAKDOWN - Zelva Studio style study (source channel)
Run 2026-12-02, Idea Lab (IDEALAB). Owner request: learn the style from the original creator, skip Kie/MIRFAN.
Channel: https://www.youtube.com/@ZelvaStudio. 33,600 subs, 14 shorts (2026-11-17 to 2026-12-01) plus 1 long video.

## Shorts studied (yt-dlp, 2026-12-02)
| id | title | date | dur | views | likes | comments | why |
|---|---|---|---|---|---|---|---|
| TeyquR714aM | Why Millions Cheer A Real Killer 🤔 | 2026-11-22 | 106 | 2,831,298 | 193,629 | 1,100 | top |
| J7AQB3W_VWY | He Paid To Feed His Killers 🤔 | 2026-11-17 | 91 | 2,217,939 | 73,260 | 593 | #2, first upload |
| vak4Wii5u54 | They Sent Divers Into A Desert Mine 😱 | 2026-11-27 | 105 | 701,773 | 18,991 | 157 | near median (~566k) |
| nS2rfO9gUKY | She Ate Toothpaste for 39 Days 😨 | 2026-12-01 | 91 | 95,542 | 4,856 | 104 | newest |

## Method
- Downloaded on GREATNESS with no cookies, as separate H.264 video and m4a audio (the old merge failure was AV1 into mp4). Subtitles hit HTTP 429, so narration was transcribed with faster-whisper small.en (word timestamps) on the box.
- Frames at 2 fps (every 0.5 s), 22 contact sheets with timestamps, all read. Plus 24 fps strips around transitions and full-res stills for line weight and caption measurement.
- Cuts measured three ways:
  - ffmpeg scene >0.3: 14 / 3 / 20 / 7.
  - True single-frame cuts (frame diff >3.5x local median): 14 / 4 / 11 / 7.
  - Big framing jumps at 0.5 s (mean diff >28): 42 / 37 / 28 / 25.
- Camera move per 0.5 s from LK optical flow plus a similarity fit (scale = push/pull, tx/ty = pan/tilt). Inlier ratio <0.4 is labelled "complex" (orbit/parallax/character motion).
  - It is an estimate: character motion can read as camera motion.
  - Per-0.5 s tables with the narration words: *_motion_0.5s.csv.
- Audio: EBU R128 (ffmpeg ebur128), RMS in speech vs word gaps (music bed level), autocorrelation F0.

## Aggregate numbers
- Optical-flow share of moving windows:

| short | push-in | pull-out | complex | drift | pan | static | tilt |
|---|---|---|---|---|---|---|---|
| TeyquR714aM | 51% | 25% | 12% | 7% | 2% | 2% | 1% |
| J7AQB3W_VWY | 50% | 22% | 8% | 8% | 5% | 5% | 1% |
| vak4Wii5u54 | 43% | 28% | 15% | 6% | 4% | 2% | 1% |
| nS2rfO9gUKY | 43% | 39% | 7% | 6% | 1% | - | 4% |

- Audio:

| short | LUFS | LRA | speech vs gaps | F0 | words | wps |
|---|---|---|---|---|---|---|
| TeyquR714aM | -17.2 | 3.6 | 10.6 dB | 123 Hz | 288 | 2.74 |
| J7AQB3W_VWY | -15.5 | 3.9 | 8.7 dB | 123 Hz | 239 | 2.65 |
| vak4Wii5u54 | -17.7 | 3.5 | 9.4 dB | 126 Hz | 281 | 2.73 |
| nS2rfO9gUKY | -16.9 | 2.6 | 9.9 dB | 117 Hz | 225 | 2.50 |

  Narration starts at 0.0 s in all four and runs to within 0.5-2.5 s of the end.
- Captions measured on full-res stills: yellow rgb (195,156,64) / (220,169,15) / (232,193,71), y 76-82%, x 31-67%, block height 41 px of 1280.

## Shot logs (0.5 s sampling; framing / move / transition / line it lands on)
Framing: ECU, CU, MCU, MS, WS, EWS, TD (top-down), OTS, LOW (low angle), POV. Move: PUSH, PULL, PAN, ARC (orbit), CRANE, WHIP (fast push or pan of 4-6 f), DOLLY-THRU, RACK, HOLD+creep.

### TeyquR714aM - Why Millions Cheer A Real Killer (105.5 s)
| t | framing | move / transition | line |
|---|---|---|---|
| 0.0-1.8 | WS, riders head-on at dusk | PULL (camera retreats ahead of the horses), dust FX | "Six men ride up to the farm" |
| 1.8-2.8 | MS gunman -> past his arm -> WS farmhouse | ARC around the gunman, then follow the gun to the target (continuous) | "and shoot" |
| 2.8-3.4 | WS farmer, arms flung | true cut; muzzle-flash bloom | "a man dead." |
| 3.5-4.0 | LOW at ground over the body, boy tiny on the porch | CRANE down + PUSH | "His eight-year-old" |
| 4.0-6.5 | WS -> CU boy on dark porch (night blue) | slow PUSH to the face | "son watches it happen." |
| 6.5-8.0 | MS boy + neighbour enters frame right | drift-right ARC | "An old neighbor" |
| 8.0-9.5 | ECU hands + revolver | WHIP-push to the insert | "puts a revolver in the boy's hands." |
| 10.0-12.5 | MCU -> CU neighbour, warm dusk | PUSH toward the eyes | "May an old man's curse rest on you" |
| 13.0-13.5 | OTS neighbour -> body on the ground | PAN/tilt down | "if you don't avenge" |
| 14.0-16.5 | LOW boy with the gun, barrel to lens | PUSH into the muzzle | "The boy is scared and furious." |
| 16.5 | ECU muzzle | defocus/RACK to black hole | "furious" |
| 17.0-19.5 | LOW MS father fist raised -> WS crowd | true cut, then PULL + CRANE back over the crowd (day blue) | "His dad's only crime?" |
| 20.0-21.0 | OTS through the crowd -> ECU boy | WHIP-push through blurred foreground heads | "against slavery." |
| 21.5-23.5 | MCU boy, rifle | PUSH, slight ARC | "The gun is so heavy he needs both hands" |
| 24.0-25.5 | WS boy practising in the yard | PULL / PAN | "but he practices" |
| 25.8-27.6 | WS montage dusk/day/night/day | 5 true cuts ~0.35 s (time passage) | "every day for years." |
| 28.0-30.0 | MS adult Pete -> WS walking | PULL as he walks | "At 15, he walks" |
| 30.0-31.0 | WS fort gate | DOLLY-THRU the gate into the fort | "into an army fort." |
| 32.0-33.0 | OTS Pete -> MCU laughing soldier | WHIP | "The soldiers laugh. Go home, kid!" |
| 33.5-35.5 | WS shooting line, smoke | PAN along the line; gun smoke | "He outshoots every one of them." |
| 36.0-38.0 | OTS colonel -> handshake MS | true cut, PUSH | "The Colonel calls him Pistol Pete." |
| 38.0-40.0 | MS -> CU Pete | PUSH to the eyes | "Now he goes hunting." |
| 40.0-44.5 | MS rider -> WS forest cabin -> window MS (two men) -> high road shot | chain of WHIP-pushes inside one move | "Two of the killers are hiding in a cabin. The kid rides up slowly." |
| 44.5-47.5 | doorway WS -> LOW MS man with rifle | PUSH / CRANE up | "One of them runs out ... grabs a rifle." |
| 47.5-49.5 | OTS Pete's gun -> LOW WS man | WHIP; shot flash | "Too slow. The kid shoots first." |
| 50.0-52.5 | POV over the body to the doorway, second man | DOLLY over the body | "The second one reaches for his gun" |
| 52.5-54.5 | OTS gun smoke -> MS Pete on horse | ARC | "and the kid drops him too. Two down" |
| 55.0-57.0 | EWS sunset rider -> CU Pete | true cut + PUSH | "four to go. He rides for days" |
| 57.5-60.5 | ECU poker man -> WS saloon table -> body falling | true cut, WHIP | "...shot him the night before for cheating at poker." |
| 61.0-63.5 | TD funeral, coffin | CRANE down | "The kid goes to the funeral anyway" |
| 63.5-66.0 | MS Pete at the grave | PUSH | "just to make sure. Three down." |
| 66.0-71.5 | WS saloon street -> brothers MS -> OTS Pete -> WS both draw | PULL, OTS hold, flash | "Next are two brothers ... Both drop." |
| 72.0-74.0 | MS -> CU Pete | PUSH | "Five down, one left." |
| 74.0-76.5 | ECU villain -> rider WS -> EWS desert sunset | true cut, PULL | "The last one runs far out west." |
| 77.0-80.0 | back of Pete in a dark doorway -> saloon interior | DOLLY-THRU the doors (warm chandeliers) | "Years later, the kid walks into his saloon." |
| 80.0-84.0 | WS table -> MCU laughing villain | PUSH | "The killer laughs ... to die, kid?" |
| 84.5-87.0 | OTS Pete -> WS flashes, smoke | WHIP, muzzle flashes | "Five shots. Three men hit the floor." |
| 87.5-91.0 | MS Pete bleeding (blood blots), smoke | slow PUSH | "The kid is bleeding, but he's still standing." |
| 91.0-94.5 | WS crowd cheering -> MS man in check suit + Pete | true cut (twist), PUSH | "All six are dead. Years later, a college..." |
| 95.0-99.5 | stadium WS -> mascot MS -> crowd EWS | true cut; PUSH/PULL; stadium light flare | "Today, millions cheer for Pistol Pete" |
| 100.0-105.5 | mascot MS, push -> wink -> PULL to WS with flare | PULL out, ends on the wide | "Almost none know those guns were bought to bury his father's killers." |

### J7AQB3W_VWY - He Paid To Feed His Killers (90.5 s; only 4 true cuts)
| t | framing | move / transition | line |
|---|---|---|---|
| 0.0-1.5 | MS old man dragged by guards, moonlit blue | PULL backwards ahead of him | "He's being dragged toward" |
| 1.5 | CU dog lunging at the lens | WHIP shock push | "a pit" |
| 2.0-4.0 | TD/high WS pit full of dogs | CRANE / PAN | "full of starving hunting dogs." |
| 4.5-5.4 | OTS old man (blurred head) -> Sultan far | HOLD | "The man who ordered it" |
| 5.4-5.6 | -> CU Sultan symmetric on throne | WHIP-push in 5 frames (24 fps strip) | "is the Sultan" |
| 5.6-7.0 | CU Sultan | slow PUSH | "he has served faithfully" |
| 7.5-9.0 | CU -> ECU old man | PUSH to the eyes | "for 30 years." |
| 9.5-10.5 | profile ECU -> OTS whispering | ARC | "Jealous rivals whispered lies" |
| 11.0-13.0 | CU -> ECU Sultan's eyes/moustache | PUSH | "the Sultan believed every word." |
| 13.4 | true cut | | "Throw him to the dogs." |
| 15.5 | whip-pan blur | WHIP | |
| 16.0-17.5 | MS guards + old man | PUSH | "The old advisor doesn't beg." |
| 18.0-21.0 | CU finger raised to the lens (foreground hand) -> ECU face | PUSH | "He asks for one thing. Give me 10 days" |
| 21.0-25.0 | WS court -> OTS -> Sultan CU | WHIP-pushes | "The Sultan shrugs. 10 days." |
| 25.0-27.0 | TD chest of gold -> hands | CRANE down | "takes 100 gold coins" |
| 27.5-29.0 | MS old man walking, warm yard | PAN follow | "walks straight to the man who keeps the dogs" |
| 29.0-31.0 | OTS -> MS dog keeper, dogs behind bars | PUSH | |
| 31.3 | true cut | | "Let me take care of them" |
| 32.0-36.5 | CU gold bag glint -> CU keeper | PUSH, glint FX | "The dog keeper thinks he's crazy" |
| 37.0-39.5 | MS exchange -> ECU keeper biting the coin -> WS kennel | WHIP | "but he takes the gold. Every morning" |
| 40.0-48.0 | WS/MS kennel with god rays, dogs foreground | slow PUSH/ARC; light shafts | "feeds ... washes ... talks to them softly ... start wagging." |
| 49.8 | true cut | | "Day 11." |
| 50.0-51.0 | CU old man, moon | PUSH | |
| 51.5-54.0 | EWS arena crowd | CRANE / PULL high | "The whole court gathers to watch." |
| 54.0-56.0 | CU rivals smiling | PUSH | "His rivals are smiling." |
| 56.0-57.5 | MS guards throw him | WHIP | "The guards throw him in." |
| 58.0-60.0 | LOW WS dogs charging the lens | PUSH toward the camera | "The dogs rush at him" |
| 60.0-63.5 | ECU dog -> CU old man licked -> TD dogs all over him | WHIP, TD | "licking his face ... their best friend." |
| 64.0-68.0 | WS Sultan -> ECU Sultan's eyes | PUSH (ECU eyes x2) | "The Sultan can't believe his eyes." |
| 68.0-70.0 | MS Sultan pointing | ARC | "What did you do to my dogs?" |
| 70.0-71.0 | high OTS over the pit edge | CRANE | "The old man looks up." |
| 71.3 | true cut | | |
| 71.5-79.5 | MCU old man between dogs | slow PUSH; HOLD | "I served you for 30 years ... they'll never forget it." |
| 81.0-82.5 | WS -> CU Sultan | WHIP-push | "The Sultan is ashamed." |
| 83.0-86.0 | MS pulls him out -> liars MS | PAN | "hands over the men who lied" |
| 86.5-88.0 | MCU old man, moon | PUSH | "And the old advisor?" |
| 88.0-90.5 | LOW WS old man walking forward with dogs | PULL ahead of him (bookends the opening move) | "He lets every one of them go free." |

### vak4Wii5u54 - They Sent Divers Into A Desert Mine (105.1 s; condensed)
- 0.0-3.0 MS miner tapping the rock, fist raised, dark blue water. HOLD+creep. "He taps on the rock, again and again"
- 3.0-4.5 Underwater teal with a "1000ft" line. PULL. "a thousand feet under"
- 4.5-5.5 CRANE up the shaft to the sun-bloom sky. "the ground."
- 5.5-8.0 LOW headframe, water spilling, WS crowd. PAN, CRANE.
- 8.0-9.5 PUSH to CU boss in a bowler hat. "thinks he's dead."
- 10.0-10.2 White lightning flash (true cuts). "A crazy storm"
- 10.5-13.5 WS rain, storm clouds. PULL.
- 14.0-17.5 CU -> WS trapped miner in an air bubble, total dark. PULL out into black.
- 18.0-20.5 CU child -> WS family table in warm window light. PULL. "Back home in Italy, he has five kids"
- 23.5-27.0 Miners banging, light shafts, water droplets.
- 25.5-26.5 Underwater teal POV.
- 27.0-28.5 CU fist taps. "tap, tap, tap"
- 29.5-30.5 Cheering WS. "He's alive!"
- 30.9 True cut to the pumps in sun.
- 32.0-35.5 PUSH to the bearded pumper, sunset. "A few centimeters"
- 36.0-41.5 Boss head-in-hands -> son. "Dad, why don't you use a diver?"
- 42.0-43.5 Comic PUSH CU -> ECU -> diver helmet. "A diver. In a gold mine."
- 44.0-47.5 WS row of divers in the desert, dust. PULL.
- 47.5-49.5 PUSH to CU Herbert Hoover. "named Herbert Hoover."
- 50.0-53.0 LOW headframe, flare.
- 53.0-56.0 CU boss holding the hose. "560 kilometers away"
- 56.5-59.5 TD train racing through red desert, smoke trail. CRANE.
- 60.0-61.5 Hose coil -> DOLLY-THRU down the shaft. "Day six"
- 62.0-67.5 Diver sinking (bubbles, caustics). PUSH.
- 67.5-68.5 ECU helmet glass, wrench tap.
- 69.0-70.5 POV gliding through the flooded tunnel toward the miner. "A tap comes back."
- 71.0-75.5 Miner + diver with food and a lamp. ARC. "Day nine"
- 76.0 ECU miner.
- 76.5-79.5 WS topside, diver strips the suit. PAN.
- 80.0-84.0 Rope tie MS -> wading through dark water. PULL.
- 85.5-87.5 TD/ECU only the mouth and nose above the water. Signature shot.
- 88.0-93.5 Low water-level tracking as the diver carries him. PAN.
- 94.0 Cage rising (dolly-thru the lift).
- 96.5-98.0 LOW CU face in sun bloom/flare. "he sees the sky." Release beat.
- 98.5-104.5 MS miner grinning, raises the lantern. PULL / HOLD. "I'm going back to the mine!"

### nS2rfO9gUKY - She Ate Toothpaste for 39 Days (91 s; condensed)
- 0.0-3.5 CU girl squeezing toothpaste onto her tongue, warm low sun. PUSH to ECU, eyes closed.
- 3.5-5.0 MS holding the tube up to the lens. "That's dinner."
- 5.0-8.0 WS crashed plane on the snow slope, fire. PULL / CRANE.
- 8.0-10.0 Drone TD over the forest, white title "Northern Canada 1963" typed on. "middle of nowhere"
- 10.5-12.0 MS -> CU broken arm. PUSH.
- 12.5-13.5 RACK from the foreground black foot to her face. "Her foot is turning black."
- 14.0-15.0 CU, breath vapour. "It's 40 below."
- 15.5-18.0 WS fire, crossed-out X graphics in the world.
- 18.5-21.0 TD cans emptying. "Gone in 10 days."
- 22.0-27.0 Tubes on a stump, OTS. PUSH.
- 27.0-31.0 Alternating CU pilot / girl holding tubes like soup. "Tomato soup... clam chowder"
- 31.0-33.0 Planes overhead, WS arms raised.
- 33.5-35.5 TD plane over the forest. "Not one sees them."
- 36.0-37.0 TD camp. "search stops"
- 37.3 True cut.
- 37.5-38.5 ECU dark-eyed girl at night. PUSH. "She's only 21."
- 39.5-41.0 TD night lying by the fire. "she wants to die"
- 42.0-42.5 ECU mother's eye -> CU mother at a window. True cut. "never knowing where she is."
- 44.0-47.5 CU pilot -> pilot leaving, WS. PULL.
- 48.0-51.0 WS alone in the snow. PULL.
- 52.0-54.5 Tube pushed into the lens (foreground). "it's all gone."
- 55.5-58.0 TD plane over the forest -> SOS in a frozen pond. CRANE down. "three giant letters"
- 58.0-61.5 ECU letters S / O / S. PAN across.
- 62.0-64.0 WS pilot walking. "That's why he left."
- 64.5-66.5 Throwing branches on the fire, black smoke puffs.
- 67.0-70.0 Plane waggling its wings, sunset. Sobbing CU.
- 70.5-72.0 EWS. "too dark to land"
- 72.0-79.0 Night blue, CU -> MS. Toes-black foreground RACK. "She might not make it."
- 78.0-81.0 Rescue pilot climbing. PUSH from behind.
- 81.5-84.5 CU manic joy. "Come here. I'll give you a big kiss."
- 85.0-86.5 Kiss gag OTS -> pilot CU.
- 87.0-88.5 Black toes -> bandaged foot.
- 89.0-91.0 WS hospital beds, window light. PULL / HOLD. "But they both survive."

## What is new vs our earlier cards
- vs inked-3d-world-2d-characters (Mr omi / Ricks Clips): same family. Zelva adds whip-push transitions instead of cuts, top-down as a geography rule, rack focus, and colour-as-morality.
  - Our whale short already has the glide, creep and night-blue switch. Missing: whip-pushes, DOF/rack, foreground layers, top-down beats, and a time-jump montage.
- vs rover-explains-2d-cartoon-lore: Rover is 16:9 long-form and hard-cut every 1.7 s. Zelva is the opposite: almost no cuts, and the camera carries everything.
- vs continuous-world-documentary-edit: shares "one camera over one world". Zelva applies it to character drama with true stories.

## Take / ignore
- Take: the camera grammar and transition rule, the 3-layer depth with DOF, light colour per beat, the caption spec, the script cadence (present tense, counters, short punches, reversal ending), the title/thumbnail pattern, the no-end-card ending, and the -16 LUFS mix with a bed ~10 dB under.
- Ignore: their characters and hot-pink skin signature, the in-world "Zelva" branding (logo on the toothpaste and jacket), their scripts and story picks verbatim, the AI-video artefacts (morphing hands, drifting backgrounds), and Kie/MIRFAN.

## Gaps
- SFX were not measured by ear. The music bed level comes from gap RMS (which includes reverb/SFX tails), and the voice character from F0 only (male, ~120 Hz).
- Optical-flow labels are estimates. Character motion can be read as push/pull.
- Framing counts: the pixel metric undercounts subtle reframes; the eye count (1.3-2 s) is approximate.
- n=4 of 14 shorts. The channel is 2 weeks old.
- Thumbnails come from the tutorial frame (6 shown) plus the 4 downloaded .webp files; the other 8 thumbnails were not opened.

Files: video/audio/thumbnail in this folder; on the box /workspace/zelva-studio-style/ (sheets/*.jpg, f/<id>/ frames, hi/ strips, *_motion_0.5s.csv, *.words.json).
