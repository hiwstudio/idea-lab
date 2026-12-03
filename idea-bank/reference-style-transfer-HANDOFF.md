# HIW Studio upgrade: make any reference video into a reusable style

You're working in `C:\Users\ALLTRON\HIWstudio`. The owner has approved this upgrade. Read
`AGENTS.md`, `README.md` and `stick-hiw/docs/STICK_STYLE.md` before you change anything.

## What the owner wants

At the moment I tell the studio what video I want, it asks me which style, and it makes the
video. I want to add a new way to use it. I give it a reference video (a YouTube link or a
local file) and say "I want this style". The studio works out the style, saves it, and then
does one of two things:
- makes a new video I describe, in that style, or
- takes the concept of the reference and makes a new video from it, with a changed story and
  details, in that style.

Every style it extracts gets saved, so I can pick it again later. This will be a commercial
product eventually, but for now I'm the only user, and I'll use it to make videos and correct
it until it's reliable.

## Most of this already exists. Extend it; don't build a parallel system

- `stick-hiw/style.json` is already a style profile. It was written by hand from the Mack
  reference and has these fields: `styleName`, `model`, `aspectRatio`, `resolution`,
  `stylePreamble`, `characterStyle`, `backgroundStyle`, `colorPalette`, `composition`,
  `negativePrompt`, `_note`.
- `stick-hiw/tools/genPrompts.ts` (around line 96) reads that one hardcoded path and adds it
  to every scene's image prompt.
- `C:\Users\ALLTRON\remotion-hub\motion-library\scripts\reference-kit.sh` and
  `motion-library\ANALYSIS-PROTOCOL.md` already pull frames, cuts and pacing evidence from a
  reference. Use them rather than writing a new frame extractor. Read the remotion-hub
  `README.md` first; it has the rules for this machine.

## What to build

1. **Style library.** Create `styles/<style-name>/` with `style.json` (the same fields as the
   current file), `source.md` (the reference link, the frames used, what was taken, and what
   was deliberately left out) and `approved/` (the approved test stills). Move stick-hiw in as
   the first entry. Existing projects and commands must render exactly as they do now: either
   keep a fallback to the old path or update every caller.
2. **Style selection.** `genPrompts.ts`, and whatever asks me "which style?", should read the
   style from the project/manifest (for example `--style <name>`, defaulting to `stick-hiw`)
   and list whatever is in `styles/`. Don't make the manifest contract stricter for old
   projects; adding an optional field is fine.
3. **Reference → style command.** For example `npm run style:extract -- <url-or-file> --name <name>`:
   - Run reference-kit to get the frames and cut/pacing stats, then actually look at the
     frames. Never write a style from a transcript, the stats or memory alone.
   - Draft `style.json` covering line quality, characters, backgrounds, palette (with hex
     values), composition and negative prompt. Write `source.md`.
   - Make 3 test stills through the existing image path (FlowDeck / Flow, the same as
     stick-hiw), then stop and ask me to approve. Don't produce any video from a style I
     haven't approved. Mark styles `draft` or `approved` in `style.json`.
4. **Keep look, motion and story separate.** `style.json` holds the look only. Pacing and
   motion notes from the reference go in `source.md`, or become motion-library templates
   under that protocol. Story is still handled by the existing director/script workflow. "Remake this concept"
   means a new original script with the same kind of idea, never a scene-by-scene copy.
5. **Corrections improve the style.** When I say "lines too clean" or "colours too bright",
   update that style's `style.json` and add a dated line to its `source.md`, so the next video
   starts from the corrected version.
6. **Docs.** Update `README.md` / `STICK_STYLE.md` so the next agent knows the library exists
   and how to add a style.

## Rules

- **Don't train or fine-tune any model.** Prompts plus approved stills are the whole mechanism.
- This only applies to the image-generated path. The Remotion puppet style is code; leave it
  alone and say clearly that reference styles don't apply to it.
- Take the style, not the property. Leave named characters, logos, mascots, watermarks and
  on-screen text out of extracted styles. Note in `source.md` what was left out.
- The repo has a lot of uncommitted work (about 430 changed files). Don't commit, revert,
  stash or reformat anything unrelated. Only touch what this upgrade needs.
- Don't change `STYLE_GUIDE.md` or the core manifest contract beyond optional additions.

## Done means

- An existing stick-hiw project regenerates byte-identical prompts (diff before and after).
- One real run: I give you a reference link (ask me for one), you produce a draft style plus
  3 stills, I approve, and a short test scene renders in that style.
- Give me a short report covering the files changed, the commands to use, what was tested,
  and anything that doesn't work yet.
