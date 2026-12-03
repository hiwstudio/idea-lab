"""Correct the existing preference and align its slug so future kb add evolves it."""
from pathlib import Path
import sys

sys.path.insert(0, r"C:\Users\ALLTRON\knowledge")
import kb

title = "Production OS supports flexible founder availability and overnight agents"
old_note = Path(r"C:\Users\ALLTRON\knowledge\notes\production-os-coordinates-existing-project-operators-within-.md")
current_note = old_note.parent / (kb.slugify(title) + ".md")
note = old_note if old_note.exists() else current_note
meta, body = kb.parse(note)
correction = Path(__file__).with_name("kb-founder-lesson.txt").read_text(encoding="utf-8").strip()
history = body.split("\n## Update ")[0].strip()
meta["title"] = title
meta["updated"] = kb.today()
if not history.startswith("What: Correction"):
    correction += "\n\n## Superseded capacity assumption — historical only\n\n" + history
kb.dump(note, meta, correction)
if note != current_note:
    if current_note.exists():
        raise RuntimeError("A destination note already exists; refusing to overwrite")
    if note.resolve().parent != current_note.resolve().parent:
        raise RuntimeError("Unexpected note destination")
    note.rename(current_note)
print("Corrected existing capacity preference; " + str(current_note))
