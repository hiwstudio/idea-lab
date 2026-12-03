# Episode 01 — Nikola

**Status:** researched, sourcing-verified, not scripted.
**Tier:** Case File (13–16 min)
**Feasibility test run:** 2026-08-18. This episode doubled as the proof that the
artifact-first format is producible on this machine. It is.

## Title (locked)

> **Nikola's Truck Was Rolling Downhill. The Stock Passed Ford.**

Formula check: proper noun ✓ · number/comparison ✓ · reversal in second clause ✓ · 58 chars.

**Alternate, now that the ending is known** — stronger, and the one I'd A/B:
> **Nikola's Truck Was Rolling Downhill. He Got Pardoned.**

## The cold open (0:00–0:25)

Trevor Milton, on camera at the 1 Dec 2016 unveiling, unnarrated:

> "you're going to see that this is a real truck, this is not a pusher."
> — SEC v. Milton ¶53

Cut straight to the aerial "In Motion" footage. No logo, no intro, no narration until
the clip ends.

## Verified facts — every one traced

| Claim | Source |
|---|---|
| Chief engineer told Milton the truck would not function unless the event was postponed; Milton proceeded anyway | SEC complaint ¶52 |
| Milton said the Nikola One "fully functions and works which is really incredible" | ¶53 |
| "this is a real truck, this is not a pusher" | ¶53 |
| Roadshow interview next day, "This is a fully functioning vehicle… It's not just a pusher" | ¶53 |
| Truck hauled to the shoot on a "lowboy" trailer; still could not run under its own power >1 year after unveiling | ¶60 |
| Towed to the top of an inclined road, filmed rolling down; repeated **three times** | ¶60 |
| Milton attended the shoot, obtained the raw footage, directed edits, approved the final cut | ¶61 |
| Final clip **sped up two-to-three times** | ¶61 |
| Posted 25 Jan 2018; caption "Behold, the Nikola One in motion." Milton drafted the text | ¶62–63 |
| Video stayed up until at least September 2020 | ¶65 |
| Market cap passed Ford, June 2020, with no vehicle delivered | CNBC / Automotive News, 9 Jun 2020 |
| Convicted of securities and wire fraud, 2022 | DOJ SDNY |
| Sentenced Dec 2023: four years, $1M fine, >$690M restitution | press reporting |
| Nikola filed Chapter 11, February 2025 | court filings / reporting |
| Trump pardoned Milton 27 March 2025 — about five weeks after the bankruptcy | CNBC, 28 Mar 2025 |
| Assets sold to Lucid; liquidating plan effective December 2025; Milton filed disputed claims against the estate | bankruptcy docket reporting |

**Needs one more pass before scripting:** the exact peak market cap. Sources disagree —
~$29B intraday on 9 Jun 2020 (CNBC/Bloomberg) vs a "$34 billion" headline (Automotive
News). The *comparison* to Ford is solid and is what the title uses. Do not put a precise
dollar figure on screen until one primary source settles it.

## The receipt — this is why the episode is better than planned

The story did not end at conviction. Sequence for the closing section:

1. Feb 2025 — Nikola files Chapter 11.
2. Mar 2025 — five weeks later, the founder is pardoned.
3. Dec 2025 — liquidating plan effective; assets go to Lucid; shareholders wiped out.
4. Milton files claims **against the estate**.

The whole episode is narratable in the channel's voice with no editorialising: state the
dates, play the footage, stop.

## Sourcing — VERIFIED OBTAINABLE

Working command on this machine (see KB note on yt-dlp 403):

```
yt-dlp --cookies-from-browser firefox \
       --extractor-args "youtube:player_client=web_embedded" \
       -f "bv*[height<=1080]+ba/b" -o "<name>.%(ext)s" <id>
```

| Artifact | ID | State |
|---|---|---|
| "Nikola One in Motion" — the core artifact | `b5TPIjiCd5c` | **Downloaded, 1280x720, 39.3s, frame-verified** |
| Unveiling, 5-min upload | `gyzP8CzKROc` | found, 360p only on that upload |
| Unveiling fragments | `f7E4eGxNPwc`, `zce-tG8PTE0` | found, low view count |
| Fuel-cell demo (Alan Ohnsman) | `NriRGAtVCb8` | found |
| Roadshow/CNET interview (¶53) | — | **NOT FOUND — see below** |

### Sourcing lesson already hit

Searching per scene drifted completely off-event: a query for the Roadshow interview
returned ghost-hunting videos and unrelated CBS News. This is the archive-first rule in
the KB — find ONE clean full upload of the 1 Dec 2016 unveiling livestream and pull every
unveiling scene from that single source, instead of one search per moment.

**Open sourcing task:** locate (a) the full unveiling livestream and (b) the Roadshow
interview, which ¶53 says was on YouTube with ~280,000 views as of Aug 2020. It may have
been removed — if so, check Internet Archive before writing any scene that depends on it.

## Legal posture

Milton was convicted and then **pardoned**. A pardon does not erase the conviction or the
findings, but the script must say "was convicted in 2022 and pardoned in 2025" wherever
the conviction is mentioned — never "fraudster", never present-tense guilt language.
Every assertion above is either a court/regulator filing or the subject's own recorded
words. No inference stated as fact. This is the channel rule, not a preference.

## Not done yet

- Full unveiling archive located
- Thumbnail composition
- Script
- The remaining 11 episodes have had no fact-verification pass at all
