## KOReels — boxing interview shorts — https://youtube.com/@koreels8

**Revised after measuring 22 of 104 videos. The first version of this card was wrong — see
"What I got wrong" below.**

Channel: 10.2k subs, ~1 upload/day, views per video from 34k to 4.79M.

**What it does.** A rigid split-screen: top pane is a recognisable fighter *talking* in a podcast
interview, bottom pane is archive fight footage illustrating the claim, one yellow all-caps
karaoke word centred on the seam. Barely any editing — median 0.15 cuts/sec, several videos have
0-2 cuts total. Titles are a fixed formula: `<Name> Calls Out / Exposes / Claims <Name>`. Every
clip is a disputed claim about a named rival.

That description is solid — it held across all 22 videos I measured.

### What I got wrong

From the first three videos I reported that fewer cuts drove the views, and that hits open
mid-claim while flops open on the interviewer's question. **Neither survives the wider sample.**

I had picked those three *because* they were extremes (two ~4.7M, one 34k), then measured a
correlation with the very thing I selected on. That is circular:

| sample | n | r(log views, cuts/sec) |
|---|---|---|
| including my 3 chosen videos, age ≥7d | 16 | **−0.56** |
| excluding them, age ≥7d | 13 | **−0.05** (t = −0.18) |

The hook rule died the same way: the 722k and 509k videos both open with an interviewer's
question, and the worst mature performer opens mid-claim.

Age also matters and I had ignored it — shorts accumulate for 1-2 weeks, so one of my
"flops" was simply uploaded that morning.

### What actually holds

- **The format is table stakes, not the variable.** Every video uses the same one; views range
  140× across them. Nothing I could measure — cuts, cuts/sec, duration — predicts which lands
  (all |r| < 0.2 on the unselected sample).
- **The variable is almost certainly subject choice** — which two fighters, how live the feud —
  which is exactly what my measurements cannot see. Stated as a hypothesis, not a finding.
- **Engagement doesn't track views either.** The highest comment rate in the set (334 per 100k)
  is on a 509k video; a 1.67M video gets 27 per 100k.

### Steal
- **The split-screen construction**: claim on top from a talking head, footage underneath paying
  off that exact claim at that instant, one high-contrast word on the seam. Cheap Remotion
  template, and it is the channel's whole production cost.
- **The formulaic title**: `<Name> <verb> <Name>`, conflict between two known parties, every time.
- **The upload cadence** (~1/day) as the actual strategy — if format doesn't predict outcome and
  subject does, volume is how you buy attempts.

### Ignore
- **Any claim that their editing rhythm is the secret.** It isn't. I tested it.
- **Their sourcing.** Reused podcast plus broadcast fight footage — a copyright claim waiting to
  happen, not a strategy to copy.
- **Their channel shape.** 10.2k subs against 4.7M-view videos is ~460×: algorithmic reach with
  no audience retained. Fine for views, useless for building a channel.

**Verdict** — adopt the format, reject the theory
**Destination** — **CutLab / Viral Clip Engine** for the split-screen template; **Channel
Workspace** for the title formula and cadence, since those are ops decisions not production ones.
**Cost** — low. One Remotion template plus a titling convention.
**Risk** — the format depends on recognisable faces making accusations about each other. Warriors
at War has no equivalent, and inventing one is the real work; do not assume the template alone
transfers.

*Measured with `watch.py` / `batch.py`. Data: `runs/koreels.csv`, `runs/meta.txt`, per-video
frames in `runs/<id>/frames/`.*
