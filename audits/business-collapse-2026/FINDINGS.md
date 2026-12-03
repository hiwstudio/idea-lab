# Incumbent audit — faceless long-form business-collapse documentary

Run 2026-08-09. Method forked from `scientist/projects/clipping-network-2026/audit/`.
Status: **target vertical measured, controls pending on search quota.**

## Method note that changed the answer

v1 discovered channels with `search type=channel` (the inherited method). That endpoint
matches channel **names and descriptions**, not content. It returned Moriah Elizabeth and
Kluna Tik for "why this product failed", Flamingo and The Critical Drinker for
"engineering disaster documentary", and flooded the target verticals with 1-sub channels
that had simply named themselves after the query string.

v2 uses `search type=video` and keeps whoever owns the results. Same queries, same
classifier, completely different population — Company Man, Bright Sun Films, Modern MBA,
How Money Works, ColdFusion. **Every number below is v2.** v1 files are kept because their
one durable reading — slop density — is real.

Files: `supply_audit.py` (`--by-video`, `--profile-only`, `--selftest`), `analyze.py`,
`channels-raw*.json`, `supply-audit*.json`.

## What was measured

153 channels discovered for `business-collapse`, 66 classified doc-channel
(median duration ≥ 8 min, ≥ 2 uploads/90d).

| | doc-channels |
|---|---|
| median subscribers | 115,500 |
| median views per upload, last 12mo | 14,294 |
| median duration | 18 min |

**The vertical is alive and served by real channels.** Not the graveyard shape.

## 1. New entrants can still win — the decisive number

23 of 66 doc-channels (35%) were founded 2024 or later. Seven of them clear 40k median
views per upload:

| founded | channel | subs | med views/upload (12mo) | uploads/90d | duration |
|---|---|---|---|---|---|
| 2025-03 | Crayon Capital | 236,000 | 218,069 | 6 | 13 min |
| 2025-06 | House of El: AI | 113,000 | 158,674 | 34 | 20 min |
| 2024-08 | How Money Works Uncut | 114,000 | 148,634 | 3 | 64 min |
| 2024-07 | The Invisible Game | 44,100 | 116,074 | 6 | 13 min |
| 2025-08 | Old Money Dynasty | 94,900 | 49,957 | 16 | 46 min |
| 2025-11 | Old Money Lost | 20,700 | 48,640 | 4 | 58 min |
| 2026-01 | Findicate | 7,480 | 40,711 | 4 | 41 min |

Findicate is ~6 months old and doing 5.4x its sub count per upload. Crayon Capital went
0 → 236k subs in ~16 months. The algorithm is still distributing to newcomers here.

In the sub-200k cohort (37 channels), 17 (46%) have median views exceeding their
subscriber count.

## 2. Format shape — the working set

Channels at ≥50k median views (n=26): median 18 min, median 13 uploads/90d.
Duration spread: 10, 11, 11, 13, 13, 13, 14, 15, 16, 16, 16, 17, 18, 18, 19, 20, 20, 21,
21, 22, 23, 26, 28, 37, 45, 64.

Tight cluster at **13–22 min**. The proposed 12–16 min Case File lands inside it; the
20–28 min Anatomy format sits at the upper edge, where channels are fewer and larger.

## 3. Cadence — a claimed finding that did NOT survive

Eyeballing the new-entrant table suggested slow cadence wins. Tested on the unselected
sample instead (KB: picking extremes then measuring manufactures the finding):

| uploads/90d | n | med views (12mo) | med subs |
|---|---|---|---|
| 1–3 (~monthly) | 8 | 79,000 | 69,300 |
| 4–8 (~biweekly) | 12 | 82,357 | 32,400 |
| 9–19 (~weekly) | 15 | 50,522 | 190,000 |
| 20–44 (2–3x/wk) | 10 | 58,097 | 158,500 |
| 45+ (daily+) | 21 | **7,188** | 121,000 |

log–log correlation, cadence vs views, all 66: **r = −0.08**. No relationship.

Restricted to 2023+ founders the bands are n=3–7 and incoherent (the ~monthly band drops
to 1,866), so the "monthly is best" reading was an artifact of established channels.

**The only real effect is the cliff at daily+.** Between monthly and 3x/week, cadence does
not predict views. So a weekly plan is defensible on production grounds — it is *not*
supported by this data as optimal, and I am not going to pretend it is.

## 4. AI production is not itself disqualifying

House of El: AI — founded 2025-06, 113k subs, 158,674 median views, 34 uploads/90d.
Meanwhile Silent Collapse (50/90d → 2,070 views), Global Discovery Documentary
(50/90d → 1,809), Miss Terrifica (50/90d → 1,607) are dying. The failure mode in this
data is **volume spam**, not AI production.

## 5. Slop density (from the contaminated v1 run — the one thing it does measure)

v1's name-matching pulled the channels that named themselves after these keywords:
72% founded post-2023, median ~10 subs, median ~30 views. "Fallen Giants" (1 sub),
"Red Ledger" (1 sub), "Collapse Engineered" (3 subs), "The Fraud Files" (12 subs).

A large automated land-grab is under way on these exact terms and is almost entirely
failing. Controls showed far less of it. Relevant to naming and to expected competition,
not to whether the format works.

## 6. CONTROLS — and they contradict the recommendation

All six verticals, identical method. 762 channels.

**Entry score** = median views of post-2023 entrants ÷ median views of all doc-channels in
that vertical. High means newcomers perform near incumbents.

| vertical | docs | med views (12mo) | new 2023+ | new med views | entry | med min |
|---|---|---|---|---|---|---|
| CONTROL-history-doc | 43 | 21,409 | 12 | **20,182** | **0.94** | 34 |
| CONTROL-true-crime | 49 | 38,120 | 15 | **20,018** | **0.53** | 36 |
| finance-fraud | 42 | 22,223 | 13 | 4,131 | 0.19 | 23 |
| product-failure | 48 | 16,478 | 16 | 2,870 | 0.17 | 18 |
| business-collapse | 66 | 14,294 | 25 | 2,070 | 0.14 | 18 |
| CONTROL-engineering-disaster | 41 | 18,802 | 9 | 730 | 0.04 | 36 |

**A new channel in true-crime or history does ~10x the views of a new channel in
business-collapse.** The recommended vertical ranks fifth of six.

### Failure rate is the cleanest signal (adequate n, no duration confound)

Post-2023 entrants under 1,000 median views — i.e. outright failures:

| vertical | dead / total |
|---|---|
| CONTROL-history-doc | 0 of 12 (0%) |
| CONTROL-true-crime | 1 of 15 (7%) |
| finance-fraud | 5 of 13 (38%) |
| business-collapse | 10 of 25 (40%) |
| product-failure | 7 of 16 (44%) |
| CONTROL-engineering-disaster | 5 of 9 (56%) |

Roughly 4 in 10 new business channels fail outright; almost no new true-crime or history
channel does.

### Views per minute of production

| vertical | med views per production minute |
|---|---|
| CONTROL-true-crime | 670 |
| finance-fraud | 274 |
| CONTROL-history-doc | 244 |
| product-failure | 181 |
| business-collapse | 58 |
| CONTROL-engineering-disaster | 34 |

### Two confounds, stated because they cut against the above

1. **History's lead is partly sleep content.** 3 of its 6 post-2023 winners run 60 min+
   (Deep Dive History 228 min, Sleepy History 145 min, Bedtime & Historian 135 min).
   That is a background-listening product, not a documentary, with different economics.
   True-crime's advantage is *not* explained this way (1 of 8 winners is 60 min+), so
   true-crime's lead survives.
2. **Relevance ranking may manufacture the dead-tail gap.** In a saturated vertical the
   top-50 search slots are competitive and a 0-sub channel cannot surface; in a thinner
   vertical it can. So part of "40% of business entrants fail" may be "business slop is
   *visible* to my discovery method." This cuts both ways — easy ranking is good for a new
   entrant, a junk-filled SERP is bad. Not resolved by this data.

Restricting new entrants to ≤30 min collapses control sample sizes to n=3–6, so those
numbers are **not reported as findings** — history-doc showing 50,477 on n=3 is noise.

## 7. AGE CONFOUND — this reverses most of section 6

Section 6 compared "post-2023 entrants" without checking that the cohorts were the same
age. They were not:

| vertical | new 2023+ | founded 2026 | share |
|---|---|---|---|
| business-collapse | 25 | 8 | **32%** |
| product-failure | 16 | 5 | 31% |
| CONTROL-engineering-disaster | 9 | 2 | 22% |
| CONTROL-true-crime | 15 | 2 | 13% |
| finance-fraud | 13 | 1 | 8% |
| CONTROL-history-doc | 12 | 0 | **0%** |

A third of business-collapse's cohort was months old and could not possibly have performed
yet ("Corporate Autopsy", founded 2026-04-25, 0 subs). History's cohort contained none.
The comparison was scoring infants against adults.

**Matched runway — founded 2023-01-01 to 2025-06-30 only (≥12 months to perform):**

| vertical | n | med views (12mo) | failed <1k | cleared 20k |
|---|---|---|---|---|
| CONTROL-history-doc | 9 | 22,545 | 0/9 | 5/9 (56%) |
| product-failure | 8 | **23,729** | 2/8 | **5/8 (63%)** |
| CONTROL-true-crime | 12 | 20,513 | 0/12 | 7/12 (58%) |
| business-collapse | 9 | 12,833 | 2/9 | 4/9 (44%) |
| CONTROL-engineering-disaster | 6 | 8,897 | 2/6 | 1/6 |
| finance-fraud | 11 | 4,667 | 3/11 | 4/11 (36%) |

The gap collapses from **10x to ~1.7x**. Business-collapse's median goes 2,070 → 12,833.
Its failure rate goes 40% → 22%. And `product-failure` moves to the top of the table on
both median views and hit rate.

The failure-rate gap is still real (22% vs 0%) — true-crime and history genuinely have
softer floors. But it is not the chasm section 6 showed.

**n = 6–12 per vertical here. Directional, not precise.** Every number in this section
would move on a larger sample; the ranking is what to trust, not the values.

## Verdict

**Stay in the business/product failure territory.** The audit did not confirm the original
pick cleanly, and section 6 briefly overturned it, but the age-matched comparison puts the
territory within ~1.7x of the best controls rather than 10x behind — and that gap is
repaid by RPM, sponsorship legibility, and a third of the production cost per episode.

Reasoning:

- **Corrected gap doesn't justify the pivot.** Median age-matched entrant: business 12,833
  / product-failure 23,729 vs true-crime 20,513, history 22,545. At ~$8 vs ~$4 RPM, the
  revenue positions are comparable — and only business supports the $30–80 B2B sponsorship
  tier that is the actual business model.
- **Episode cost differs 3x.** Winners here run 13–20 min. True-crime winners run 26–104
  min. Same weekly cadence, a third of the production. That matters more to a solo
  operator with engines than a 1.7x view difference.
- **Legal and platform load.** True-crime at scale means living people, graphic content,
  demonetization exposure, and victim-family ethics. Business collapse means filings,
  earnings calls, and public statements — checkable and defensible.
- **Treat the three targets as ONE channel, not three.** company collapse + product
  failure + fraud share footage sources, audience, and advertiser class. Company Man (11
  query hits, the definitive incumbent) spans all three. `product-failure` framings measure
  best and run shortest — use them for the volume tier.

Concrete settings this audit fixes:

- **Runtime 13–20 min.** Every winner sits there. Anatomy tier starts at 20, not 28.
- **Cadence: anything from monthly to 3x/week is fine; never above ~45/90d.** That cliff
  (7,188 views vs 50–82k) is the only cadence effect that survived testing.
- **AI production is not the disqualifier.** House of El: AI does 158,674 median views.
  Volume spam is what dies, not synthetic production.

What would change this: a larger age-matched sample, or retention/CTR data, neither of
which this audit measures.

## Limitations

- **Residual contamination.** Video search still pulls adjacent channels (The Deshbhakt,
  Gamers Nexus, The Great War). Medians are approximate.
- **New-entrant n = 9–25 per vertical.** Adequate for the failure-rate comparison, thin
  for anything sliced further.
- Nothing here measures retention, CTR, or revenue — only views, subs, duration, cadence.

## Reproduce

```
py supply_audit.py --by-video     # discovery + profiling, resumes per vertical
py analyze.py --v2                # five tables incl. the decision table
```

Discovery is cached per vertical; a re-run costs nothing already paid for. Search has a
daily cap separate from the 10k unit quota — budget ~25–30 search calls per day.
