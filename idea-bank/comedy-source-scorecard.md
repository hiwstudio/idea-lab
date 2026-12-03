## Comedy podcast source scorecard — for multi-podcast-longform-clips

Measured 2026-08-25. 15 candidate sources profiled by full catalogue; 7 shortlisted and put
through a competition pass (3 queries x 20 results each). yt-dlp only, no API quota.
audits/comedy-source-scorecard-2026/

Scored on unclipped inventory in the winning subgenre, per KB. Subscriber count is not a
column on purpose.

## The table

                 episodes  hours  ep med views  self-clip  serious 3rd-party clippers
  Kill Tony         548    1,052     609,500       3%      4  (475k-2.3M medians)
  Theo Von          689    1,097     416,000      14%      3  (Comedy Burst n=28 owns it)
  TigerBelly        563      776     311,000       3%      2  (best ratio)
  Basement Yard     423      521     480,000      16%      1  (official does 759k)
  Bad Friends       356      427   1,300,000       1%      5+ (most crowded)
  Stavvy's World    198      357     249,500       3%      2  (weak, 75-97k)
  Joe Budden      1,627    3,025     271,000      28%      2  (official n=43)

Eliminated: Whatever (6 episodes, 87% self-clipped - already its own clips channel),
MSSP (0 episodes, Patreon-gated), YMH (3,490 hrs but only 79k median - inventory you
cannot get watched is not inventory), Bertcast (37% self-clipped, 79k), 85 South (24%,
106k), Fighter & Kid (25%, 127k), Are You Garbage (134k), Trash Tuesday (85k).

## The finding that matters

There is no open water. EVERY source has both an official clips channel and 2-5
established third-party long-form clippers running 200k-4M medians: Comedy Burst (n=28 on
Theo Von), Charo Comedy Clips (n=21 on Bad Friends), Raymonday (n=12 on Kill Tony),
The Joke Hive (n=12), Joke WRLD (567 videos, spans all of them).

That is not a reason to skip - it is what a working market looks like. These medians are
8-150x the entire story-podcast vertical (26,250). Demand here is real and the feed pushes
content over channel. Pody Pod entered the MOST crowded ecosystem measured (MSSP, 5+
clippers) at 8k subs and still cleared 26.5k median. Entry is survivable; empty is not
the thing to look for.

## Roster: three sources, 2,925 unclipped hours

1. THEO VON      1,097 hrs, 14% self-clipped, 416k/episode.
   Interviews with topical substance and stories - the closest fit to the Pody Pod shape
   (comedians on a topic). Comedy Burst proves the exact format at 24 min / 697k median.
2. TIGERBELLY      776 hrs, 3% self-clipped, 311k/episode.
   Best demand-to-competition ratio on the board: only 2 real third-party clippers.
   Bobby Lee's confessions/stories are inherently assembly-able.
3. KILL TONY     1,052 hrs, 3% self-clipped, 609k/episode - highest demand at low harvest.
   Bits and crowd work, not topics, so the assembly shape is "best of <comedian>" -
   already proven by JokeWRLD ("Best of Shane Gillis as Donald Trump", 10M).

Deliberately not Bad Friends (highest demand/episode at 1.3M but the smallest well and the
most crowded field) and not Joe Budden (3,025 hrs is the biggest public well, but 28%
self-clipped, an official channel owning 43 of 60 results, and hip-hop commentary is
personality-driven in the way the KB predictor calls source-loyal).

## Caveats

- Rights posture is inferred from the survival of existing clippers, not from any policy
  statement. Comedy Burst n=28 and Charo n=21 persisting is evidence of tolerance, not
  proof of it. Verify per source before volume.
- Upload cadence and channel age are UNMEASURED. yt-dlp flat channel listings carry no
  timestamp, so per_week reads 0 for every source and was dropped rather than reported.
- Contamination was live in both passes and every candidate was read by hand. score.py's
  own rival column is not trustworthy - its len>=2 filter dropped real clippers and it
  ranked a motivational-speech channel (Ben Lionel Scott) as the top Fighter & Kid clipper.
