# Long-form podcast clipping — breakout test
Run 2026-08-25 · 391 channels discovered · yt-dlp, zero API quota

## Method (differs from clipping-network-2026 — deliberately)
Discovery by video search, keeping the channels that own the results (KB: `type=channel`
matches names/descriptions and floods a vertical with 1-sub impostors).
Classifier is a LONG-FORM band (median 8–45 min), not the `<=180s` short-form definition —
under the shipped classifier every channel in this format reads as "longform-active" and
the vertical would have returned a meaningless zero.
Test unchanged: subs < 50k AND median views > 25k.

## Result

                       discovered  long-form  vertical median  real breakouts
  story-podcast            181         88         26,250            1
  CONTROL-info-podcast     210        124         15,000            0

Both raw candidates were hand-checked. Only one survived.

**Pody Pod — REAL.** 8,090 subs, 36 videos, 26,500 median, top 377k (3.3x).
Third-party clipper of Matt & Shane's Secret Podcast (Shane Gillis, Louis CK, Matt McCusker).
Every video is a themed assembly with a subject-first title and the guests after the pipe:
"Teddy Roosevelt: The Wildest President Ever | Louis Ck Shane Gillis & Matt MSSP" (377k),
"WW2 in the Pacific was INSANE" (335k), "Nixon Was Paranoid AF" (137k). 12–48 min.
This is the exact format the card prescribes, running at 3.3x on 8k subs.

**Andrew Hu — CONTAMINATION, discarded.** 5,730 subs / 41,000 median looked like the
control's breakout. It is a Google software engineer posting original career vlogs
("How To Pass Technical Interviews", "My Google Internship Resume"). Not a clip channel.
The control's real count is 0 of 124.

## What this does and does not establish

CONFIRMED, and now on a second axis: info/tech/business long-form clipping does not
produce breakouts. 0 of 124. The 3,002-channel audit measured this on short-form; it
holds for long-form too. The vertical median is also 1.75x lower (15,000 vs 26,250).

WEAKER THAN HOPED on the target side. One breakout in 88 is not the demand-outrunning-
supply picture combat short-form gave (4 breakouts, 4.9x and 7.9x). Pody Pod clears the
bar at 3.3x — real, but thin.

DENOMINATOR IS UNRELIABLE. The 8–45 min band cannot separate originators from clippers,
and the story vertical is dominated by originators — MrBallen, penguinz0, SunnyV2,
Doctor Mike, Mr. Nightmare, Shawn Ryan Show all classify as "long-form clip". The true
count of third-party clippers among the 88 is far smaller, so 1-of-88 understates the
rate by an unknown factor. Do not quote it as a rate.

## The refinement that matters

Both channels found working in this format are COMEDY-sourced, not story-sourced:
  JokeWRLD  764k subs, 567 videos, 141k median — Theo Von, Shane Gillis, Bad Friends
  Pody Pod  8k subs,   36 videos,  26.5k median — Gillis, Louis CK, McCusker on history
Pody Pod's topics are history; its SOURCE is a comedy podcast, and the comedians are the
reason the history is watchable. The card's "story/outrage/combat" subject call came from
@jr86vn26's n=13. The two channels that actually work are personality-driven comedy with
a topical wrapper. That is a sharper target than "story".
