from pathlib import Path
import json

ROOT = Path(r'C:\Users\ALLTRON\channel')
TIKTOK = ROOT / 'Tiktok'
STAGE = Path(__file__).resolve().parent
PROFILE = Path(r'C:\Users\ALLTRON\AppData\Local\ChannelTikTok\throughcut')
DATE = '2026-10-17'

registry = {
    'schema_version': 1, 'updated': DATE, 'platform': 'tiktok',
    'posting_method': 'browser-tiktok-studio', 'port_range': [9401, 9499],
    'accounts': [{
        'slug': 'throughcut', 'display_name': 'Throughcut', 'handle': None,
        'profile_url': None, 'status': 'awaiting_login', 'port': 9401,
        'profile_path': str(PROFILE), 'folder': 'throughcut',
        'youtube_slug': 'throughcut', 'youtube_folder': str(ROOT / 'channels' / 'throughcut'),
        'youtube_url': 'https://www.youtube.com/@throughcut',
        'identity_verified_at': None, 'login_persistence_verified_at': None,
        'posting_workflow_verified_at': None,
    }],
}

files = {
    'AGENTS.md': '''# TikTok account operations

Owner-authorized TikTok scope, 2026-10-17. This subtree manages TikTok accounts through dedicated Chrome profiles and TikTok Studio, overriding the root's YouTube-only domain assumption here.

Read README.md, workspace/registry/accounts.json and the selected account's AGENTS.md and profile.md. The JSON registry owns account identity, port, profile and YouTube mapping; update accounts.md alongside it. Never infer a TikTok handle from its YouTube name.

Use the registered profile and fixed loopback CDP port only. Never reuse SeatPass 9222/proxy 9224, personal Chrome, another account's profile, or exported cookies. Run workspace/scripts/browser.ps1 -Account <slug> -Action Check before browser control. Open uses the saved profile; do not delete it or kill unrelated browsers. Stop on port ownership mismatch. Owner completes login/checkpoints manually.

For “also post on TikTok” from a YouTube project, resolve youtube_slug to one account, read that account's context, identify the exact asset, and follow workspace/playbooks/publishing.md. Keep platform outcomes independent. Upload/post only under a current explicit owner request covering the selected media and TikTok destination. Setup/login authorization alone does not authorize an upload.

Production stays with the linked YouTube project/engine. Reference completed media by absolute path, source content ID and SHA-256; do not generate duplicate masters. No automatic all-channel cross-posting, API connection or network tunnel. Comments, analytics collection and posting automation are unvalidated until exercised separately. Never invent metrics or publication success.
''',
    'README.md': r'''# TikTok account workspace

Each account is a self-contained project directly under this folder. Shared registry, browser helpers and playbooks live in workspace/. Throughcut is the first account; its actual TikTok handle awaits owner login and visible verification.

Open the dedicated login browser from PowerShell:

```powershell
& 'C:\Users\ALLTRON\channel\Tiktok\workspace\scripts\browser.ps1' -Account throughcut -Action Open
```

Use `-Action Check` for ownership/port inspection or `-Action Studio` to open Studio in the same profile after login. These commands never upload or publish. They require access to host process/network metadata; sandboxed agents may need their normal escalation mechanism.

Throughcut: port **9401**; persistent profile **C:\Users\ALLTRON\AppData\Local\ChannelTikTok\throughcut**. The profile stores the login; the port addresses it. Do not clear or synchronize this directory. No Google/Chrome sync is needed. A session can expire.

See workspace/playbooks/onboarding.md for new accounts and workspace/playbooks/publishing.md for the first posting test. Only Throughcut is registered. Allocate subsequent accounts from 9402 upward after checking saved reservations and live listeners; never auto-reassign an existing port.
''',
    'workspace/registry/accounts.json': json.dumps(registry, indent=2) + '\n',
    'workspace/registry/accounts.md': r'''# TikTok account registry

Updated 2026-10-17. Readable mirror of accounts.json; update both together. Never assume a handle based on the brand name.

| Account | Verified handle | Status | Port | Profile | YouTube project |
|---|---|---|---|---|---|
| Throughcut | Pending owner login | awaiting_login | 9401 | C:\Users\ALLTRON\AppData\Local\ChannelTikTok\throughcut | C:\Users\ALLTRON\channel\channels\throughcut |

Reserved allocation range: 9401-9499. Throughcut owns 9401. 9402 onward is unallocated, not guaranteed free. Identity, login persistence and posting verification are separate onboarding checkpoints. Browser startup evidence is in throughcut/qa/browser-startup.json.
''',
    'workspace/playbooks/onboarding.md': '''# TikTok onboarding

1. Confirm brand slug and optional existing YouTube mapping. Create one project from _TEMPLATE; do not assume the TikTok handle or create a new platform account without the owner's instruction.
2. Check accounts.json for unique slug, profile path and port. Allocate from 9401-9499 after checking active host listeners. Keep existing assignments stable. Update JSON and Markdown registry together.
3. Use a dedicated C:\\Users\\ALLTRON\\AppData\\Local\\ChannelTikTok\\<slug> user-data directory. Keep it outside source control. Run browser.ps1 -Account <slug> -Action Open. It verifies port/process ownership and Chrome CDP availability; it does not prove login.
4. Owner signs in manually. Inspect TikTok's own signed-in profile/Studio account identity; record the actual handle, profile URL, verification time and evidence in registry/profile. Do not infer identity from a public profile page or the browser's port.
5. When the owner is ready, close only this dedicated profile and reopen it with the same command; verify signed-in identity again. Record login_persistence_verified_at only after this check. Never interrupt an active owner login to test persistence.
6. Prepare one owner-selected completed master for the first posting test using publishing.md. Setup is complete when the browser is ready for login; account onboarding remains pending until identity and persistence are verified.
7. Later validate analytics/comment workflows separately. No API or WSL proxy is configured for the Windows-local pilot.
''',
    'workspace/playbooks/publishing.md': '''# Browser-driven TikTok publishing

Current capability: account folders, registry, browser launch/check and this operating procedure. An account-aware uploader has not been tested or enabled. Posting test waits for owner login and selection of an exact asset. Do not claim a future helper is already operational.

1. Resolve the selected account through accounts.json. Run browser.ps1 -Account <slug> -Action Check, then verify the visible signed-in handle against the registry before any upload. Login checkpoints are owner-handled.
2. Select the precise approved completed master from the linked YouTube project; record content ID, absolute media path, SHA-256 and YouTube reference. Keep the original bytes. Prepare TikTok caption, cover, audio, visibility and timing; review the current composer's supported controls/limits. Throughcut's AI disclosure remains owner-managed under its standing instructions. Do not copy SeatPass's Your brand toggle or commercial event copy automatically.
3. Record a queue job with independent TikTok status. Confirm current owner authorization covers the exact asset, destination and publication choices before upload; a request to set up/login is not a posting request. Existing explicit authorization does not need to be requested again.
4. Reuse the same registered browser. Open Studio with browser.ps1 -Action Studio. Drive observed visible UI/native file chooser through the available browser tools. SeatPass precedent: page-level CDP/native chooser worked after browser-level attach timed out; historical helper hardcodes 9222/captions and must not be run against this account unchanged. Read current UI rather than assuming old selectors or limits. No cookies, passwords or session-token extraction.
5. Review uploaded preview/caption/cover/audio/visibility/timing before final Post. Submit once. If the outcome is uncertain, mark unknown and inspect Studio before any retry. Under-review or temporary Only me is not verified public and is not a reason to re-upload.
6. Verify the actual post on the expected account, playback and visibility. Save ID/URL and evidence in qa/. Append attempt/result to post-log.jsonl and update queue. Only verified public posts are published. Keep YouTube state unchanged; never repeat a YouTube upload because TikTok failed. Duplicate prevention uses account + content_id + media_sha256 and checks existing submitted/review/unknown/published records and Studio.

Queue statuses: prepared, submitted, under_review, published, failed, unknown. Include job_id, content_id, media_path, media_sha256, caption, cover/audio/settings, authorization reference, TikTok status/post ID/URL and verification evidence. Never put browser credentials in queues or logs.

Workflow provenance: SeatPass chat Review SeatPass project (01a108d0-4db9-7230-8d43-934e99e0cf92), docs/tiktok-workflow.md and scripts/tiktok-video-cdp.cjs outputs documenting October 9 portrait uploads. Current WSL source was unavailable during planning; retrieve it if adapting that helper rather than assuming it is installed here.
''',
    'workspace/scripts/browser.ps1': (STAGE / 'browser.ps1').read_text(encoding='utf-8'),
    'throughcut/AGENTS.md': '''# Throughcut TikTok starting point

Read ../AGENTS.md, ../workspace/registry/accounts.json, profile.md and ../workspace/playbooks/publishing.md. Linked YouTube source: C:\\Users\\ALLTRON\\channel\\channels\\throughcut. Load its AGENTS/profile and selected asset records for media tasks.

Use profile ChannelTikTok/throughcut and port 9401 only. Actual TikTok handle awaits manual login and visible verification. Owner requested setup/login now, with posting to be tested later. Do not upload during this setup. Throughcut AI disclosure remains owner-managed. Retain provenance and ask the owner to handle disclosure choices during the future posting review.

Existing media lives in the YouTube project's completed-shorts/ or completed-videos/. Link approved exact files; do not reproduce the production engine. Caption/cover decisions belong here. Track TikTok publication separately from YouTube. Follow current owner direction over historical defaults.
''',
    'throughcut/profile.md': r'''# Throughcut TikTok profile

- Slug: throughcut
- Display brand: Throughcut — The part worth watching.
- TikTok handle / URL: pending visible owner login verification; do not assume @throughcut.
- Status: awaiting_login
- Port: 9401
- Browser user-data directory: C:\Users\ALLTRON\AppData\Local\ChannelTikTok\throughcut
- YouTube project: C:\Users\ALLTRON\channel\channels\throughcut
- YouTube: https://www.youtube.com/@throughcut
- Brand source: linked YouTube profile.md and assets/branding/.
- Content: finished, self-contained ideas from long conversations, with original voices and meaning preserved. Reuse approved media when explicitly selected for TikTok; TikTok caption/cover/CTA preferences await the first posting review.
- AI disclosure: owner-managed; do not change it automatically.
- Identity verification / persistence test / first upload: pending.
- Analytics and comments: manual browser observations only when requested; workflow untested.
''',
    'throughcut/content/README.md': '# Throughcut TikTok content\n\nAccount plans and caption drafts live here. Reference existing finished media in the linked YouTube project by content ID, absolute path and SHA-256. No videos have been selected for the pilot yet.\n',
    'throughcut/content/calendar.md': '# Throughcut TikTok calendar\n\nNo posts scheduled. First test awaits login and owner selection of a video.\n',
    'throughcut/publishing/queue.json': json.dumps({'schema_version': 1, 'account': 'throughcut', 'updated': DATE, 'jobs': []}, indent=2) + '\n',
    'throughcut/publishing/post-log.jsonl': '',
    'throughcut/analytics/README.md': '# TikTok analytics\n\nStore dated browser observations with account handle, collection time and evidence. No API connected; no analytics collected or verified yet.\n',
    'throughcut/docs/decisions.md': '# Throughcut TikTok decisions\n\n## 2026-10-17 — Dedicated account workspace and login browser\n\n**Decision:** Owner selected Throughcut as the first TikTok account project, linked to its existing YouTube project. Fixed port 9401 and dedicated persistent Chrome profile.\n**Why:** Preserve account login and route cross-posting requests without switching accounts.\n**Impact:** Setup and owner login now; posting test later. Actual handle, login persistence and posting remain unverified.\n',
    'throughcut/qa/README.md': '# Setup and publication evidence\n\nbrowser-startup.json records Chrome port/profile ownership only, never signed-in identity. Save later identity, login-persistence and posting evidence here without secrets.\n',
    '.gitignore': '# Defensive: browser sessions belong outside this workspace.\nprofiles/\nbrowser-profiles/\n**/Cookies*\n**/Login Data*\n**/Local State\n',
}
for relative in ('AGENTS.md', 'profile.md', 'content/README.md', 'content/calendar.md', 'publishing/queue.json', 'publishing/post-log.jsonl', 'analytics/README.md', 'docs/decisions.md', 'qa/README.md'):
    content = files['throughcut/' + relative]
    if relative == 'publishing/queue.json':
        content = json.dumps({'schema_version': 1, 'account': '<slug>', 'updated': None, 'jobs': []}, indent=2) + '\n'
    elif relative in ('AGENTS.md', 'profile.md', 'docs/decisions.md'):
        content = '# Account ' + relative.removesuffix('.md') + '\n\nCopy this project to <slug>, then complete onboarding. Read ../AGENTS.md and ../workspace/playbooks/onboarding.md. Fill brand, actual verified handle, YouTube mapping, dedicated profile and unique fixed port in the registry before launching. Do not copy Throughcut identity or disclosure settings.\n'
    else:
        content = content.replace('Throughcut', 'Account').replace('throughcut', '<slug>')
    files['_TEMPLATE/' + relative] = content

def append_once(path, marker, text):
    existing = path.read_text(encoding='utf-8-sig')
    if marker not in existing:
        path.write_text(existing.rstrip() + '\n\n' + text.rstrip() + '\n', encoding='utf-8')

def main():
    # Preflight all new-file targets before any write; preserve unrelated contents.
    for relative, content in files.items():
        target = TIKTOK / relative
        if target.exists() and target.read_text(encoding='utf-8') != content:
            raise RuntimeError(f'Refusing to overwrite existing changed file: {target}')
    if PROFILE.exists():
        raise RuntimeError('Profile already exists; inspect before repeating initial installation.')
    for relative, content in files.items():
        target = TIKTOK / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding='utf-8')
    PROFILE.mkdir(parents=True)
    routing = '''## TikTok account routing — owner direction 2026-10-17

TikTok account operations live in `Tiktok/`, alongside YouTube projects in `channels/`. The YouTube-only domain assumption above does not apply to that subtree or explicit TikTok/cross-post requests. Read `Tiktok/AGENTS.md` and `Tiktok/workspace/registry/accounts.json`; resolve `youtube_slug` to the matching TikTok project, then load its profile and publishing playbook. Throughcut is the first registered account; the actual handle awaits login verification. TikTok uses dedicated Chrome profiles/fixed loopback ports and browser-driven Studio; existing YouTube API/registries remain their own source of truth. No automatic cross-posting or upload authorization is implied by account setup.'''
    for name in ('AGENTS.md', 'CLAUDE.md', 'README.md'):
        append_once(ROOT / name, '## TikTok account routing — owner direction 2026-10-17', routing)
    append_once(ROOT / 'channels/throughcut/AGENTS.md', '## Linked TikTok project — 2026-10-17', '''## Linked TikTok project — 2026-10-17

For an explicit TikTok/cross-post request, read `../../Tiktok/AGENTS.md`, `../../Tiktok/workspace/registry/accounts.json` and `../../Tiktok/throughcut/profile.md`. Use its dedicated browser profile on port 9401. Reference this channel's exact approved completed media; keep TikTok outcomes separate and do not infer its handle from YouTube. Setup is authorized; posting test follows login and a selected-asset request.''')
    append_once(ROOT / 'channels/throughcut/social/README.md', '## TikTok cross-posting — 2026-10-17', '''## TikTok cross-posting — 2026-10-17

Account operations: `../../../Tiktok/throughcut/`; registry: `../../../Tiktok/workspace/registry/accounts.json`; procedure: `../../../Tiktok/workspace/playbooks/publishing.md`. Port 9401 uses a dedicated persistent Chrome profile. Handle awaits owner login verification. “Also post this on TikTok” uses the selected completed file and independent TikTok queue/history. YouTube comments continue to use the existing authorized API workflow above.''')
    data = json.loads((TIKTOK / 'workspace/registry/accounts.json').read_text())
    assert data['accounts'][0]['port'] == 9401
    assert data['accounts'][0]['handle'] is None
    assert (TIKTOK / 'throughcut/publishing/post-log.jsonl').stat().st_size == 0
    print(json.dumps({'created_project_files': len(files), 'project': str(TIKTOK / 'throughcut'), 'profile_created': str(PROFILE), 'posting_jobs': 0, 'login_verified': False}, indent=2))

if __name__ == '__main__':
    main()
