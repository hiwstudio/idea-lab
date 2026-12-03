# Pilot spec — global "now-playing" music slideshow (TikTok photo mode, no voice)
Plan only. Based on the @thesounddiary_ measurement (FINDINGS.md). Rules checked live 2026-10-30 (sources at bottom).

## 1. Account
- **Personal account. Not Business.** TikTok's own help page says Business accounts only get the Commercial Music Library (CML) and "don't have access to our general music library". Personal accounts get both the general library and the CML [S1, S2]. CML does include some label tracks, but it is not the full catalogue, and the legend and pop songs below are what this format runs on [S3].
- Catch: on a Personal account, general-library Sounds are licensed for personal, non-commercial use only. Paid brand deals or promoting a business with those tracks is not covered [S4]. Decide that before monetising.
- Name placeholders (branding is the user's call): `[Placeholder] Liner Notes Daily` · `[Placeholder] The Replay Room` · `[Placeholder] Side B Society`.

## 2. Song selection rule
Evidence: the @thesounddiary_ hits were songs people already love (Aṣa "IDG" 23.2k, BNXN "If You Like" 174.7k, "Dog Eat Dog" 77.8k). Format and hashtags didn't separate hits from flops. Song choice is the lever.
**Rule:** a huge artist (a fanbase that recognises the song in 1s), but a **deep cut, B-side, album track or older single, not the artist's #1 hit**. Why: (a) "underrated / not talked about enough / everyone moved on" claims only make sense if the song isn't everywhere. (b) Fans comment to agree ("finally someone said it") or to argue, and both drive reach. (c) #1 hits have crowded sound pages. This is a hypothesis to test, not proven. Check every track exists in TikTok Sounds on the account before scheduling; I can't confirm catalogue availability from outside the app.

| Bucket | Song | Claim angle |
|---|---|---|
| A Legends | Michael Jackson — Human Nature | "best MJ song, no debate>>>" |
| A | Michael Jackson — Butterflies | "MJ made this in 2001 and nobody talks about it 😭" |
| A | Whitney Houston — Run to You | "the most underrated song on The Bodyguard" |
| A | Prince — Adore | "Prince's best vocal, and it's not close" |
| A | Bob Marley — Turn Your Lights Down Low | "the Marley song people forget" |
| A | Bob Marley — Waiting in Vain | "hits differently every single time" |
| A | Stevie Wonder — As | "Stevie's greatest love song>>>" |
| B 2000s R&B/pop | Beyoncé — Me, Myself and I | "early Beyoncé was different 💎" |
| B | Destiny's Child — Cater 2 U | "real ones know this one" |
| B | Alicia Keys — Like You'll Never See Me Again | "can we talk about this bridge?" |
| B | Usher — Superstar | "Confessions' most slept-on track" |
| B | Amy Winehouse — Love Is a Losing Game | "the saddest song ever written. Prove me wrong" |
| B | Ne-Yo — Because of You | "2007 was undefeated>>>" |
| C Recent pop deep cuts | The Weeknd — Out of Time | "best song on Dawn FM, no debate" |
| C | Taylor Swift — august | "folklore's best track 💐" |
| C | SZA — 20 Something | "SZA wrote this and everyone just moved on? 😭" |
| C | Frank Ocean — Pink + White | "still sounds fresh every summer" |
| C | Doja Cat — Streets | "Doja's best song and it's not the one you think" |
| C | Harry Styles — Matilda | "this intro>>> 😭" |
| C | Dua Lipa — Hallucinate | "Future Nostalgia's most underrated track" |
| C | Bruno Mars — Talking to the Moon | "Bruno's most underrated song>>>" |

## 3. Claim-line playbook (one line, centred on slide 1)
Write each line as a statement the viewer agrees with. **Never open with "I personally…"**: both "I personally…" posts in the sample were bottom-tier (264 and 219 views). Avoid "my favorite song atm" (also a flop).
1. Can we talk about how good this song actually is? 😭🔥
2. Still [Artist]'s best song to me>>> 😌
3. A song that's not talked about enough. 🎧
4. [Artist] made this and everyone just moved on? 😭
5. This song hits differently every single time>>> 💎
6. This intro on [Album]>>>> 😭🔥
7. [Year] [Artist] was on a different level>>>
8. Real ones know this one 💐
9. The most underrated song on [Album], no debate
10. [Artist] & [Feature] created something special 💎
Conventions: 1–2 emoji at the end only (😭🔥 💎 💐 🎧 😌). Use ">>>" or ">>>>" to mean "better than everything". Keep it to ≤12 words. The post title is a short tag-line ("Give [Artist] his flowers 💐"). Caption = ≤5 hashtags (#fyp #[artist] #[genre] #nostalgia #music). TikTok caps hashtags at 5 [S6].

## 4. Slides
- **Slide 1:** an original, clean photo of a real place: sky at dusk or blue hour, a city at night, a travel view, a window view. Take it from the user's own camera roll, or shoot a batch on walks. **No stock and no AI images.** They look less authentic, and stock carries other people's rights and may fail the originality check (§7). No memes or screenshots: the reused meme slide was in both Aug 4 posts (970 and 264 views). Text: TikTok's own text tool, white or yellow, centred at about 40–45% of the frame height, medium size, 2–3 lines max. Keep it clear of the bottom 20% where the UI sits.
- **Slide 2:** a real now-playing screenshot from the user's own player, with the song actually playing (cover art, title, progress at 0:20–0:45). Crop out app logos where you can. A "superimposed logo" is one of TikTok's unoriginal-content examples [S8]. The sample's Spotify screenshots still hit, so this is a judgement call, not a rule.
- **Sound:** pick the official track in TikTok Sounds (never an "original sound" re-upload). One sound plays across the whole carousel [S5]. Carousels don't let you trim or set the start point; TikTok takes the track as-is [S6]. Video posts cap licensed music at 60s [S7]. Every @thesounddiary_ post I measured ran 60s or less (51 of 68 exactly 60s). **Not confirmed:** whether the 60s cap officially applies to photo mode. TikTok publishes no carousel-specific limit.

## 5. Posting
- 3-week test, **2 posts a day, every day (~42 posts)**, at the same two times. Batch-make each week on one day. No gaps; a missed day gets made up the next day, never skipped for weeks.
- Times (**assumption**, untested for this account; aimed at US evening plus EU evening). In Guatemala time: **11:00** (17:00 UTC; noon ET and 17:00–18:00 London after US/EU clocks change) and **19:00** (01:00 UTC; 20:00 ET, 17:00 PT). Re-check after week 1 with TikTok Studio's audience-activity view.
- Post by hand in the app. The Content Posting API can't pick a specific track [S9].

## 6. Measurement
Log per post (sheet): date/time, song, artist, bucket (A/B/C), claim template #, photo type (sky/city-night/travel/window), slide count; and at 48h and 7d: views, likes, like rate %, saves, shares, comments, FYF-ineligible flag (TikTok Studio analytics [S10]).
- **Weeks 1–2, vary the bucket only.** Rotate A/B/C evenly. Keep the claim templates on a fixed rotation and the photo type mixed the same way.
- **Week 3, vary the claim template only**, inside the best bucket. Photo rules stay fixed throughout.
- Benchmarks (from @thesounddiary_, 64 posts older than a day): median **778** views; **7 of 64 (~11%) reached 10k+**.
- **Success at ~40 posts:** median ≥ 778 **and** ≥ 3 posts at 10k+ (~7%). We're starting from zero followers. → move to a routing decision.
- **Keep going for 2 more weeks:** median 300–778, or 1–2 posts at 10k+.
- **Kill:** median < 300 **and** zero posts at 10k+, **or** more than 25% of posts flagged FYF-ineligible.

## 7. Risks
- **Rights:** TikTok only. Sound licences stay inside TikTok [S4, S11]. Never cross-post to YouTube Shorts or Reels with the track; downloaded TikToks lose the licence. A Business account kills access to the catalogue (§1).
- **Originality:** TikTok's 2026-09-24 guidelines make "unoriginal or reused material without anything new" ineligible for the FYF. Their examples include someone else's watermark or a superimposed logo, and low-effort or minimally edited content [S8, S12]. The original photo and our own claim line are the "something new". A screenshot-only post isn't.
- **Copycat ease:** anyone can copy this in minutes. The only edge is song taste plus consistency.
- **Spike reliance:** ~82% of @thesounddiary_ views came from 7 posts. Judge on median + 10k rate over 40 posts, never on one post.

## 8. What Idea Lab will NOT do
No account creation, no posting, no scheduling, no building tools, no buying anything. This spec is the deliverable. Routing and execution belong to whichever project the user picks.

## Sources (checked live 2026-10-30)
- S1 https://support.tiktok.com/en/using-tiktok/growing-your-audience/switching-to-a-creator-or-business-account
- S2 https://ads.us.tiktok.com/resources/help/article/commercial-music-library
- S3 https://www.fastcompany.com/91539144/inside-the-secret-tiktok-library-that-turns-songs-into-brand-soundtracks
- S4 https://www.tiktok.com/legal/page/global/music-terms-us/en
- S5 https://support.tiktok.com/en/using-tiktok/creating-videos/editing-tiktok-videos-and-photos · https://support.tiktok.com/en/using-tiktok/creating-videos/making-a-post
- S6 https://www.planoly.com/help/creating-content/add-music-to-tiktok-posts (third-party scheduler help, updated 2026-08-31)
- S7 https://www.universalmusicforcreators.com/news/the-60-second-tiktok-rule · https://www.epidemicsound.com/blog/how-to-add-music-to-tiktok/
- S8 https://www.tiktok.com/community-guidelines/en/integrity-authenticity (effective 2026-09-24)
- S9 https://ugcapi.dev/formats/tiktok-photo-carousel-api/
- S10 https://support.tiktok.com/en/safety-hc/account-and-user-safety/for-you-feed-video-eligibility
- S11 https://www.tiktok.com/legal/page/global/commercial-music-library-user-terms/en
- S12 https://www.tiktok.com/community-guidelines/en/fyf-standards
