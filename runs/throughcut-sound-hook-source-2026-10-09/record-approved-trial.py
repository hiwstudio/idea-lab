from pathlib import Path
import subprocess

root = Path(r'C:\Users\ALLTRON\channel\channels\throughcut')
heading = '## 2026-10-09 — Owner-approved suspense opening trial for Shorts'
trial = '''

## 2026-10-09 — Owner-approved suspense opening trial for Shorts

Owner approved the Idea Lab proposal: “Okay, so I guess we should try this on, on, the shorts.” This authorizes a creative trial; effectiveness is unmeasured. Apply on the next suitable independent Short. The completed Dark Earth, Hidden Earthworks and Amazon Garden masters remain approved references; a comparison using any existing Short must be a separate review revision.

- Begin the original speech immediately with a quiet suspense cue underneath. Match the cue to the actual question/emotional promise; do not force horror music onto every topic.
- Choose the cue's exit from the real dialogue timing: resolve or fade at the meaningful turn. Keep the story-matched soundtrack coherent through the rest of the Short, avoiding two competing beds.
- Select through the shared audio workflow at C:\\Users\\ALLTRON\\assets\\music\\WORKFLOW.md. Use reviewed shared assets, or prepare a small reusable cue set if none fits. Do not assume the TikTok recording itself is the production asset.
- Preserve separate editable dialogue and cue tracks. Prepare paired private review exports from the same edit: existing scoring versus suspense opening. Review speech intelligibility and cue transitions in real time, then run normal final audio QA. Do not claim listening review from measurements alone.
- Record cue ID/source, exact in/out timing, chosen mix and review result in the selected production's cue sheet/edit plan. Listening preference is preliminary; different Shorts' view counts do not isolate the cue's effect.

Reference: https://www.tiktok.com/@perfectbar/video/7649156061957475615 (10.38s; sampled frames inspected; TikTok credits howlingindicator; audio not auditioned). Idea card: C:\\Users\\ALLTRON\\idea-lab\\idea-bank\\throughcut-sound-hooks.md.
Status: trial approved and recorded; no Short selected or audio revision rendered in this Idea Lab session. Publishing follows the channel's existing approval workflow.
'''

for rel in ['docs/production-workflow.md', 'docs/production-handoff.md', 'docs/decisions.md']:
    p = root / rel
    assert p.resolve().is_relative_to(root.resolve())
    old = p.read_text(encoding='utf-8-sig')
    if heading not in old:
        with p.open('a', encoding='utf-8') as f:
            f.write(trial)
    assert heading in p.read_text(encoding='utf-8-sig')
    print(f'Verified approved trial: {p}')

p = Path(r'C:\Users\ALLTRON\idea-lab\decisions.md')
entry = '2026-10-09 | Throughcut suspense sound hooks — owner approval | adopt with changes — trial approved | Throughcut / CutLab | Owner: “Okay, so I guess we should try this on, on, the shorts.” Recorded in channel workflow/handoff/decisions for the next suitable edit; paired private comparisons, immediate speech, topic-matched cue. No audio revision rendered or retention effect established.\n'
if entry.strip() not in p.read_text(encoding='utf-8-sig'):
    with p.open('a', encoding='utf-8') as f:
        f.write('\n' + entry)

body = '''What: Owner approved trying suspense opening cues on Throughcut Shorts on 2026-10-09, promoting the earlier proposal to an authorized trial.
Why: Owner wants to test curiosity from an anticipatory opening sound; no retention benefit is established.
Use when: Next suitable independent Throughcut Short. Original speech begins immediately; cue follows topic and resolves at a meaningful spoken turn. Use shared reviewed audio and preserve editable tracks. Compare private variants before treating it as a general style.
Evidence: Direct owner message in Idea Lab: “Okay, so I guess we should try this on, on, the shorts.” Updated channel docs/production-workflow.md, production-handoff.md and decisions.md. No media was edited in this approval-recording session.
'''
subprocess.run([
    r'C:\Users\ALLTRON\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe',
    r'C:\Users\ALLTRON\knowledge\kb.py', 'add',
    '--title', 'Throughcut suspense opening cues are a proposed topic-matched experiment',
    '--tags', 'throughcut,audio,hooks,idea-lab,user-preference',
    '--project', 'Throughcut', '--agent', 'codex', '--confidence', 'high'
], input=body, text=True, encoding='utf-8', check=True)
