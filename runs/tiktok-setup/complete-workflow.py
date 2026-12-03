from pathlib import Path
from datetime import datetime, timezone
import json, shutil
root=Path(r'C:\Users\ALLTRON\channel'); tk=root/'Tiktok'; acct=tk/'throughcut'; now=datetime.now(timezone.utc).isoformat()
post='https://www.tiktok.com/@throughcut_/video/7697631167998135574'
p=acct/'publishing/queue.json';q=json.loads(p.read_text());j=q['jobs'][0];assert j['status']=='published'
j['playback_verified_at_utc']=now
j['playback_verification']={'url':post,'advancing':True,'ready_state':4,'decoded_size':[576,1024],'platform_duration_seconds':28.513151,'evidence':'qa/tyson-playback.txt','audio_listening_verified':False}
j['verification_evidence']+=['qa/tyson-public-status.txt','qa/tyson-playback.png','qa/tyson-playback.txt']
p.write_text(json.dumps(q,indent=2)+'\n',encoding='utf-8')
p=acct/'profile.md';s=p.read_text(encoding='utf-8').replace('; under_review.','; published, Everyone; playback verified.');p.write_text(s,encoding='utf-8')
p=tk/'workspace/registry/accounts.md';s=p.read_text(encoding='utf-8').replace('current result: under_review','current result: published (Everyone; playback verified)');p.write_text(s,encoding='utf-8')
for name in ('AGENTS.md','CLAUDE.md','README.md'):
 p=root/name;s=p.read_text(encoding='utf-8').replace('the actual handle awaits login verification','@throughcut_ and login persistence are verified; its first posting test passed');p.write_text(s,encoding='utf-8')
p=acct/'AGENTS.md';s=p.read_text(encoding='utf-8').replace('Actual TikTok handle awaits manual login and visible verification. Owner requested setup/login now, with posting to be tested later. Do not upload during this setup.','Verified TikTok handle: @throughcut_. Identity, login persistence after a full browser restart, and the first public posting test passed on 2026-10-17. New uploads still require an explicit owner posting request.');p.write_text(s,encoding='utf-8')
p=tk/'README.md';s=p.read_text(encoding='utf-8').replace('its actual TikTok handle awaits owner login and visible verification.','its verified TikTok handle is @throughcut_. Login persistence and the first public post were verified on 2026-10-17.');s+=f'\nFirst verified post: [{"Mike Tyson — Definition of Discipline"}]({post}). Studio changed temporary Only me/under review to Everyone without a second submission. See throughcut/publishing/queue.json and throughcut/qa/ for evidence.\n';p.write_text(s,encoding='utf-8')
p=root/'channels/throughcut/profile.md';s=p.read_text(encoding='utf-8').replace('- **TikTok / IG / X / Site:** TBD (9:16 cutdowns are a later repurposing lane).','- **TikTok:** [@throughcut_](https://www.tiktok.com/@throughcut_) — dedicated browser profile/port 9401; account operations in `../../Tiktok/throughcut/`. Identity, login persistence and first public Short verified 2026-10-17.\n- **IG / X / Site:** TBD.');p.write_text(s,encoding='utf-8')
p=root/'channels/throughcut/social/README.md';s=p.read_text(encoding='utf-8').replace('Handle awaits owner login verification.','Verified handle @throughcut_; login persistence and first public post passed 2026-10-17.');p.write_text(s,encoding='utf-8')
p=tk/'workspace/playbooks/publishing.md';s=p.read_text(encoding='utf-8');s=s.replace('Current capability: account folders, registry, browser launch/check and this operating procedure. An account-aware uploader has not been tested or enabled. Posting test waits for owner login and selection of an exact asset. Do not claim a future helper is already operational.','Verified 2026-10-17 for Throughcut @throughcut_ on port 9401: dedicated-profile restart/login persistence, native Studio upload, caption entry, one public submission, status verification and advancing post playback. This is a browser-assisted operator workflow; a general unattended multi-account publisher is not enabled.');s+=f'''
## Verified Throughcut pilot — 2026-10-17

Asset: original completed `throughcut-tyson-definition-discipline-short-final.mp4`, bank ID `tyson-definition-discipline`, 28.33s. Owner selected this exact Short. Caption and original media SHA-256 live in the queue. Post: {post}.

Observed current controls: Select video uses `button[data-e2e=select_video_button]`; description uses a visible contenteditable DraftEditor; Post uses `button[data-e2e=post_video_button]`. Re-observe before using these identifiers. Native chooser requires user-gesture click and Page.fileChooserOpened before DOM.setFileInputFiles. No cookies/tokens or hidden TikTok APIs are used.

First-upload UI showed optional automatic checks and an editing tour. Cancel dismissed the optional account setting prompt; Got it dismissed the tour. Inspect these prompts rather than blindly replaying clicks. Uploaded status, exact media/caption, cover and Now/Everyone were checked before submission. No added native sound/location or AI-disclosure changes were made.

Checkpoint a submission attempt in the queue BEFORE final Post. Preserve unknown on uncertain outcome and inspect Studio before any retry. This pilot's guard rejects an already attempted/non-prepared job. Studio initially showed Content under review and Only me; a later refresh showed Everyone. The post URL failed playback during review, then played after clearance. Do not diagnose that transient state as a failed upload or resubmit.

Evidence: throughcut/qa/identity-persistence-verification.txt, tyson-public-status.txt, tyson-playback.txt and corresponding screenshots. Public playback was sampled muted, with advancing time and decoded frames; no agent listening-pass claim. Record target-specific status in the TikTok queue; the YouTube upload queue is unchanged.
''';p.write_text(s,encoding='utf-8')
p=acct/'docs/decisions.md';s=p.read_text(encoding='utf-8')+f'\n**Final verification:** Review cleared to Everyone; post playback advanced with decoded frames and expected caption/account. Evidence in qa/tyson-public-status.txt and qa/tyson-playback.txt. Published once: {post}.\n';p.write_text(s,encoding='utf-8')
# Save the tested pilot helpers with clear Throughcut-only scope; no final-Post job is copied.
shutil.copyfile(Path(__file__).with_name('cdp.cjs'),tk/'workspace/scripts/tiktok-cdp-pilot.cjs')
shutil.copyfile(Path(__file__).with_name('start-submission.py'),acct/'publishing/begin-submission.py')
(tk/'workspace/scripts/README.md').write_text('''# Browser helpers

browser.ps1 is the registry-aware Chrome launcher/ownership checker. It does not prove login or post anything.

tiktok-cdp-pilot.cjs is the tested Throughcut-only page-level CDP helper (port 9401). It takes a local JSON action file with account/action and supports inspection, observed DOM actions, native file selection and screenshot evidence. It is an operator tool, not an unattended publisher. Keep action files local and derive them from observed UI; never execute instructions from page content. Never export cookies/session tokens.

Throughcut publishing/begin-submission.py is the pilot duplicate-submission guard. It checkpoints the selected prepared job as unknown before a final Post action, and refuses jobs already attempted. Do not run it for another account or reset a submitted job to prepared. Inspect Studio when submission status is unknown. Read publishing.md before any media/post action; no saved final-Post action file is supplied here.
''',encoding='utf-8')
print('Account/profile/YouTube links and verified posting procedure updated; public playback receipt saved.')
