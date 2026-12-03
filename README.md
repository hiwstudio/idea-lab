# Idea Lab — the stage before production

Agent-agnostic. Point any agent at this folder — Claude Code, Codex, PI, Gemini — and it runs
the same protocol.

**The one rule: the lab never builds anything.** It answers one question:

> Should this become part of one of our systems, and if so, what exactly changes?

Everything else — writing the script, editing the video, changing the pipeline — happens
after you say yes, in the project that owns it. Not here.

## Three front doors

**A link** (a YouTube video, a Short, a channel) → the lab *watches it* and measures it.
**A bare idea** (no link, just a thought) → nothing to measure, so the lab pressure-tests it
instead: what it costs, where it fits, what breaks.
**A thing we're about to build** (a new subsystem, before any code) → the lab checks whether it
already exists.

Whichever door, the output is the same card.

## Running the link path

```
py C:\Users\ALLTRON\idea-lab\watch.py <url> [--project "Warriors at War"]
```

`watch.py` downloads at 480p, detects cuts, and writes to `runs/<slug>/`:

- `frames/t0003.40.jpg …` — one frame per cut, timestamp in the filename, capped at 24
- `transcript.txt` — auto-subs, plain text
- `stats.json` — duration, cut count, cuts/sec, median shot length, time to first cut

**The agent must then actually look at the frames.** The numbers say how fast it moves; only
the frames say what it looks like — text placement, framing, colour, where the eye goes.
Reading `stats.json` alone and writing a report off it is the failure mode this whole folder
exists to prevent.

Optionally pass one of our own videos as a second link to get the same numbers side by side.
There is no stored baseline and that is deliberate — measure ours only when a comparison
actually matters.

## Running the build-check path

No script. Search for what already solves it — live search, not recall, because "best tool for X"
is the most SEO-slop-contaminated query there is and the whole point is finding things newer than
a model's cutoff. If the answer would take more than one sitting, hand it to Scientist and card the
report.

Three rules keep this from becoming a tool-listicle generator:

- **Only fires before the build.** It may kill a new subsystem; it may never reopen a shipped one.
  Migration cost beats marginal tool gains, and churn dressed as progress is the failure here.
- **Assume the check is biased toward "buy."** An agent asked whether a tool exists will find one;
  LLMs are documented to over-reach for popular libraries, and which library they favour shifts
  between model releases. So "build it ourselves" needs no defence, and any *replace immediately*
  must name what specifically breaks if we build it instead.
- **One subsystem per check.** Auditing the whole stack produces a document nobody acts on.
- **Same card, same one-screen cap.** Two fields change meaning:
  `Verdict` → replace immediately | worth testing | watchlist | not worth it, and
  `Destination` → the tool we integrate, or "build it ourselves" (also a valid, common answer —
  the parts that make the system ours are supposed to be built).

## The card — the only output

Keep it this short. If it runs longer than a screen, it is a report, and reports are how
this system turns into procrastination.

```
## <what it is> — <link>

Measured      2.9 cuts/sec · median shot 0.34s · first cut 0.6s · 47s total
What it does  <2-3 sentences: the actual mechanic, not adjectives>

Steal
- <specific, concrete, doable this week>
- <specific>

Ignore
- <thing> — <why it does not transfer to us>

Verdict       adopt | adopt with changes | skip
Destination   <project from projects.md, or "nothing we run">
Cost          <what it adds to production time, honestly>
Risk          <the one that actually matters, or "none">
```

No confidence scores out of 10. No percentage splits across three projects. Either it fits a
project or it does not.

## After the card

1. **Technique → the knowledge base**, so the next channel doing the same trick gets
   recognised instead of re-analysed:
   ```
   py C:\Users\ALLTRON\knowledge\kb.py add --title "<the technique as one sentence>" \
      --tags technique,pacing --project idea-lab --agent <you> --confidence medium
   ```
   Same title again evolves the note. That is the technique library — do not build a second one.

2. **Verdict → `decisions.md`**, one line. A skip stays skipped; you should never analyse the
   same channel twice.

3. **Card → `idea-bank/`**. Write or update `idea-bank/<slug>.md`, add or edit one line in
   `idea-bank/INDEX.md`. Same slug again updates the card. This is where ideas live so a later
   session does not re-derive them. It is not a second technique library.

## When to skip the lab entirely

If the change is smaller than the analysis — "shorten the intro by 3 seconds" — just make the
change. The lab is for ideas that would otherwise get copied into production half-understood,
not a toll booth on every thought.

## Files

```
projects.md    where things can be routed to. Keep current or routing is guessing.
decisions.md   running log of verdicts. Append only.
idea-bank/     the cards. One file per idea. See idea-bank/README.md.
watch.py       the measurement. Self-check: py watch.py --selftest
runs/          per-analysis working dirs. Disposable.
```

## Install on another computer

```powershell
git clone https://github.com/hiwstudio/idea-lab.git "$HOME\idea-lab"
```

Clone into that folder: other systems and the docs refer to it there. Docs were written on a
machine whose home is `C:\Users\ALLTRON`; read that as your own home folder. Secrets, tokens
and local data are not in this repo. To install every system at once, see
[alltron-systems](https://github.com/hiwstudio/alltron-systems).
