## TikTok account workspace alongside YouTube

Assessed      2026-10-17 · Throughcut foundation installed; @throughcut_ identity and login persistence verified after a full dedicated-browser restart. Owner-selected Tyson Definition of Discipline Short published once, cleared review to Everyone and passed sampled public playback. Post: https://www.tiktok.com/@throughcut_/video/7697631167998135574.
What it does  Self-contained account projects directly under the existing `C:\Users\ALLTRON\channel\Tiktok\`, linked to YouTube projects by brand slug. Reuse SeatPass's TikTok Studio browser workflow. Owner selected **Throughcut** for the first test.

Steal
- Layout: `Tiktok/AGENTS.md`, `README.md`, shared `workspace/registry/accounts.json` + readable `.md` mirror, `workspace/playbooks/`, `workspace/scripts/`, `_TEMPLATE/`, and `throughcut/`. Each account gets `AGENTS.md`, `profile.md`, `content/`, `publishing/queue.json`, `publishing/post-log.jsonl`, `analytics/`, `docs/decisions.md`, and `qa/`.
- Propose **Throughcut: 9401**, then allocate **9402 upward** from 9401–9499. Check saved allocations and live listeners before assignment; these ports are not yet reserved or verified free. Stop on collisions. Leave SeatPass's 9222 and proxy 9224 intact.
- A fixed **user-data directory** preserves each login; the port connects the operator to it. Throughcut profile: `C:\Users\ALLTRON\AppData\Local\ChannelTikTok\throughcut`. Use separate sibling directories for other accounts, outside project/version-control data. Sessions can still expire. Windows-local browser control and loopback CDP suffice; no API or tunnel.
- Registry owns slug, verified TikTok handle, profile path, port, linked YouTube slug/folder and onboarding status. Root Channel instructions route TikTok requests; YouTube projects get a pointer in `social/`. “Also post this on TikTok” resolves the mapping and selected asset without changing YouTube registry semantics.
- Reference the approved final media by path, content ID and hash. Prepare TikTok caption/cover/audio/settings separately. Track target outcomes independently: `prepared`, `submitted`, `under_review`, `published`, `failed`, `unknown`. Keep post ID/URL and verification evidence; a TikTok failure must not repeat a successful YouTube upload. Verify Studio before retrying uncertain submissions.

Ignore
- SeatPass's hardcoded port/captions, Facebook IDs, event-specific rules, automatic Your brand disclosure and all-social default. Adapt the helper to account configuration and current observed UI; choose settings per post.
- A duplicate production engine or automatic cross-posting. Explicit publication instructions covering the exact asset and TikTok destination count as authorization; clarify only unresolved choices.

Verdict       adopted — Throughcut browser login and public posting pilot passed
Destination   Channel Workspace (`channel/Tiktok`)
Cost          Shared registry/template/helper adaptation, then one manual login per account. Analytics/comments require separate validation later.
Risk          Wrong-account or duplicate posting. Verify signed-in handle before upload; submit once and verify playback/visibility. Never copy credentials/cookies.

First test    Scaffold Throughcut → check/assign port → launch profile → owner signs in → record actual handle → reopen to verify persistence → prepare one selected existing video → review exact caption/cover/settings → publish when authorized → verify account, playback and visibility → record URL and test duplicate prevention. Platform review remains pending until verified public.

Evidence      Initially empty Tiktok folder and Channel instructions/registries inspected. SeatPass chat **Review SeatPass project**, ID `01a108d0-4db9-7230-8d43-934e99e0cf92`, contains full outputs of `docs/tiktok-workflow.md` and `scripts/tiktok-video-cdp.cjs`, recording October 9 successful portrait uploads. Helper uses visible DOM/native file chooser and page-level CDP after browser-level attach timed out. Current WSL source path was unavailable; retrieve current source before adapting that uploader. Owner then authorized setup: 26 project/template files plus a browser startup receipt were created, YouTube routing links added, and the dedicated Chrome profile opened on 9401. Host checks confirmed correct process/profile ownership and loopback-only listeners; /json/list showed Log in | TikTok at https://www.tiktok.com/login. Installed registry and empty queue parsed successfully. No upload performed; identity/persistence/posting tests remain pending.

Source        [Chrome requires a custom user-data directory for remote debugging](https://developer.chrome.com/blog/remote-debugging-port?hl=en).
