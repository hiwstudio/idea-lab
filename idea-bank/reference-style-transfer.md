## Reference-video style transfer for the animation engine — ChatGPT share 6adca6a4

Measured      bare idea (no reference video supplied yet) · full share read 2026-10-24
What it does  Owner gives the engine a reference video (e.g. YouTube) + "make me X in this style"
              or "remake this concept with a new story". Engine extracts the look, saves it as a
              reusable style, and produces an original video in it. Later: a commercial feature.

Already exists (build-check)
- `HIWstudio/stick-hiw/style.json` IS a "Style DNA" — built by hand from the Mack reference;
  `genPrompts.ts` already reads it into every scene's image prompt.
- `remotion-hub/motion-library/` (`scripts/reference-kit.sh` + `ANALYSIS-PROTOCOL.md`) already
  turns a reference into frames/cuts/pacing evidence and parameterised motion templates.
- So the gap is glue, not a new system: reference -> draft style.json -> approved test still.

Steal
- Move style files to `HIWstudio/styles/<name>/style.json` (stick-hiw becomes the first entry);
  engine asks "which style?" from that folder instead of a fixed list.
- One command: reference URL -> reference-kit frames -> agent reads frames -> drafts style.json
  (same fields as stick-hiw) + `source.md` (link, frames used, what was NOT taken) -> generates
  3 test stills -> owner approves -> saved. No video is produced from an unapproved style.
- Keep look vs. story separate: style.json = look only; pacing/motion -> motion-library
  templates; story structure -> HIW_DIRECTOR. "Remake this concept" = new script, never a beat copy.
- Each owner correction ("lines too clean") edits that style's file, so the style improves per use.

Ignore
- Training/fine-tuning a model — prompts + approved stills get there first; revisit only with data.
- The 5-module "platform" (Analyzer/Director/Evaluator...) — those roles already exist in the studio.
- Commercial UX, accounts, uploads — after ~5 owner-made videos in 3+ extracted styles hold up.

Verdict       adopt with changes
Destination   HIW Studio (image-based stick-hiw path) + Remotion Hub reference-kit
Cost          ~1 session to build the glue; ~20–30 min per new style (analysis + 3 stills + approval)
Risk          Transfer works only on the image-generated path; the Remotion puppet look is code
              and cannot be swapped by a JSON. And for commercial use: style is free to borrow,
              specific characters/logos are not — the extractor must drop named characters.
