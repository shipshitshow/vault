# Machines, files and account access

Where the work runs, where files live and how an agent reaches each service. This repo is public, so it holds no secrets, no tokens and no account or environment ids. Where a value is account-specific, it says "ask Vincent". Read [working rules](agent-rules.md) first.

## The Mac Studio

- Everything that needs Vincent's machine runs on the **Mac Studio**, never the MacBook (13 Nov). In a Claude project, the Remote Control environment id for the Studio is not recorded here: ask Vincent once and save it in that account's own memory.
- Do not show a folder picker or a device card, and never ask Vincent to start Remote Control himself (13 Nov).
- Keep the Studio Remote Control session open between jobs in a thread. Ending the session also ends his approval, so the next job posts a new consent card; end it only when the thread's work is finished or he asks. Delete scratch files after each job (12 Nov).
- A Remote Control session also receives Vincent's later thread messages and may answer them itself.
- Approval for a session to read a secrets file (an `.env`) is Vincent's own typed words in the thread. A card tap is ignored by the safety classifier. Ask for the typed line in the same message that starts the session (13 Nov).
- Dev work happens in `~/www/shipshitshow` (a checkout of `show.shipshit.dev`). The Studio's primary checkout can be far behind `origin/master` with local edits; run scripts from a clean worktree of `origin/master` and delete it afterwards.
- Do not touch Vincent's external drive.

## Content tree (media lives only here)

Media is not in any repo. It lives only on the Studio in `~/content` (13 Nov: all edited content moved to the Studio, even when a session starts on the MacBook; no auto-sync, and do not set up the Unison sync unless he asks again).

| Path | What |
| --- | --- |
| `~/content/brands/shipshitshow/projects/<YYYY-MM-DD>_<YYMMDD>/` | One folder per episode: `episode.json`, `project.md`, `raw/`, `final/`, `work/` (3 Dec, layout in [brand/editing.md](../brand/editing.md#pipeline-and-gates)) |
| `~/content/brands/shipshitshow/_assets/` | Shared assets: banner (`banner/youtube/banner-2560x1440.jpg`), the reusable episode kit (`episode-kit/`), music, outro template, host sources (`sources/hosts/`), transitions |
| `~/content/_labs/shipshitshow/` | Experiments and labs |
| `~/content/brands/shipshitshow/README.md` | The layout rule; `SHIPSHITSHOW_CONTENT_ROOT` overrides the root |

- Never use the show repo's old `editing/projects/` for a new episode. It is retired.
- `~/attentionntwrk` holds only Remotion code projects (teaser, explainer, music beds), no episode work.
- The MacBook reaches `~/content` over an SMB share of the Studio's folder. Remount it after the Studio sleeps. Enabling sharing needs Vincent's clicks in System Settings; agents do not change system settings (15 Nov).
- **One copy of everything.** Never create backup or archive copies in random places. Delete what is not needed. Clean up temp files, worktrees and clones. Delete a published episode's `work/` and keep only `final/` (3 Dec).
- **Never touch the episode currently being edited** when you restructure folders (3 Dec).
- Deleting existing files on the Studio or S3 needs Vincent's own typed OK naming the action and the target (14 Nov).
- `~/Desktop/thumbnails` is an iCloud-synced folder shared by the MacBook and the Studio: a delete on one deletes on both. Cloud-only placeholders cannot be read from bash; stage them first. Check that an asset has a Studio or S3 copy before deleting it (11 to 15 Nov).

## Thumbnail masters on S3

- Canonical masters are the clean, unstamped, one-pass thumbnail renders at `s3://cdn.shipshit.dev/shipshitshow/masters/{livestreams,videos,shorts}/<youtubeId>/` (12 Nov). S3 is the single store.
- Only validated thumbnails go in `masters/`: the one that is live. Never candidates, variants or tests; those stay in the Lab (14 Nov). Upload the clean master the day it ships.
- The Studio's AWS credentials can put, delete and list under `masters/` but cannot read or head objects, so verify an upload by listing or by ETag/MD5.
- The Codex CLI keeps its raw one-pass image outputs in `~/.codex/generated_images/` on whichever Mac ran it; recover a master from there if needed.
- The show repo's `editing/thumbnail-masters/` is never cleaned or deleted; the edit scripts read it.
- Real logos and profile pictures live on the app CDN, not on disk: the Redis key `thumbnail-resources`, files at `cdn.shipshit.dev/shipshitshow/resources/<sha256>.<ext>`, browsable in the producer app's Library > Assets. Look there first for every person and logo, and say plainly when one is missing (13 Nov).

## Keys and secrets

- The show app's keys, YouTube keys included, are in `apps/app/.env.local` in the Studio's primary checkout. Use that file. Never ask Vincent for keys, never print a secret, never copy one into a repo, a thread or a file in this vault.
- The YouTube scripts (`youtube:sync`, `youtube:update`) need `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_CHANNEL_ID_MAIN` and the `KV_REST_API_URL` / `KV_REST_API_TOKEN` pair. Run them with `bun --env-file=<primary checkout>/apps/app/.env.local` from a clean worktree.
- Env values for a cloud session go in the project's cloud environment settings. Vincent enters the values; never set secrets for him (13 Nov).
- Working YouTube OAuth tokens live in the Vercel KV (`youtube:refresh_token:main` and `:clips`), reached through that env file. Refresh-token copies in other env files were dead on 10 Nov 2026. Do not look for credentials anywhere else.

## YouTube

- A cloud container can read public playlist metadata and thumbnails (`i.ytimg.com`). YouTube answers a cloud video download with "Sign in to confirm you're not a bot" (HTTP 429): download media on the Studio. The folder-access proxy returns 403 for `googleapis`, so every YouTube Data, Analytics or Reporting API call needs a Remote Control session on the Studio (10 Nov).
- The repo scripts upload and schedule videos and set thumbnails, Shorts covers included, through the API. Prefer `bun run youtube:sync` and `youtube:update` over the browser.
- **Related video and comment pinning have no API.** Do them yourself in YouTube Studio in the Studio's signed-in browser (Chrome or Brave signed in to the Ship Sh*t Show channel; the channel is selectable there). Never hand them to Vincent (2 Dec). Probe the connected browsers for the signed-in one instead of asking which (11 Nov).
  - Related video on a Short: `https://studio.youtube.com/video/<id>/edit`, the "Related video" button, click the target in the picker grid, check the label, Save (top right). The picker's search box does not take typed text. The picker lists public videos only, so link the Shorts after the episode is live.
  - End screens can be set on a private video once it has processed. Elements may not overlap or sit too close; read the `ytve-endscreen-editor-preview-overlay-item` rects with JS, then drag.
  - Test & compare for thumbnails and titles is also Studio-only.
- Thumbnails: `i.ytimg.com/vi/<id>/maxresdefault.jpg` is the uploaded custom thumbnail (for a Short, the 9:16 cover centred in a 16:9 frame). `oar2.jpg` is YouTube's automatic vertical frame, not the cover; auditing covers from it gives wrong results.
- YouTube Analytics API: views, watch time, average view, `audienceWatchRatio` retention curves and traffic sources work. Impressions and click-through rate do not: they exist only in the Reporting API reach reports (`video_thumbnail_impressions`, `video_thumbnail_impressions_ctr`) or a Studio export. Live concurrent-viewer queries are rejected.
- YouTube allows about 23 thumbnail uploads per channel before answering 429 `uploadRateLimitExceeded`. After one, wait about 24 hours and try a single upload first, then go in batches of 10 with a pause.
- CDN and S3 writes use the Studio's `genfeedai` AWS profile; the `shipshitdev` profile is read-only on the bucket.
- The channel inventory at `apps/app/data/youtube/channel-inventory.json` covers the main channel only. List the clips channel separately.
- YouTube auto-caption VTT has a whitespace-only line after each cue's timestamp line. Parse by the `-->` line, not by blank-line blocks, or the first caption line is dropped.

## Livestreams

- Vincent schedules streams himself in Restream. Never create YouTube broadcasts or schedules, not even private ones, unless he explicitly asks (16 Nov). No "[LIVE]" in stream titles. The first 30 seconds of every stream are a deliberate countdown timer. The Restream background is `option-d-registration.png` (kept in `~/Movies/shipshitshow/broadcast/countdown-bg/` on the Studio, with a copy in the edit kit). Scene rules are in [brand/editing.md](../brand/editing.md#livestream-scenes-and-broadcast).

## Social accounts and routes

- **X.** @shipshitdev is the show account. No agent posts from the show app (its scopes are read-only), and the Studio's browser is not signed in to @shipshitdev. Draft posts only; Vincent schedules the tweet himself.
- **Instagram and X publishing** go through Genfeed: the `shipshitdev` organization, `shipshitshow` brand, which has Instagram @shipshitdev and X @shipshitdev connected (2 Dec). Do not move or reconnect them and do not ask again. Genfeed's "AI-generated" label defaults on; turn it off for real footage. Shorts also go out as Instagram Reels.
- **LinkedIn (4 Dec).** The video itself never goes to Genfeed (too large) and is not uploaded to LinkedIn. The agent writes the post or article that pushes the video, with the YouTube link, and publishes or schedules it through Genfeed under Vincent's own brand once he OKs it on a card.
- **Articles** are produced in a separate Genfeed session with a `HANDOFF-GENFEED.md` in the article folder (3 Dec).
- Nothing is published or scheduled on any of these without Vincent's OK on a card ([working rules](agent-rules.md)).

## Change log

- 2026-12-04: LinkedIn route changed (Vincent): the post or article goes through Genfeed, never the video. Added the thumbnail upload rate limit and the CDN write profile.
- 2026-12-03: first version, exported from project memory (Vincent, via the coordinator). Environment ids, hostnames, account ids and credentials are deliberately left out: ask Vincent.
