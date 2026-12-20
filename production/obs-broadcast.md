# OBS live broadcast setup

Local-first OBS setup for the Tuesday Ship Sh*t Show, designed to replace Restream once verified on a live show.

## Architecture

- **OBS Profile & Scene Collection:** `Ship Shit Show` (both menus must match before going live).
- **Encoder:** Apple VT H264 hardware encoder, `1080p30 @ 6,000 kbps CBR`, `48 kHz` Stereo AAC `160 kbps`, local `hybrid_mp4` recording reusing the stream encoder (`RecEncoder=none`).
- **Multistreaming:** `obs-multi-rtmp` (`0.7.3.0`, matched to OBS `32.1.0` / `Qt 6.8.3`). YouTube RTMPS is the main output; Twitch, Kick, X, and LinkedIn (`720p30 @ 3,500 kbps`) are extra targets with `sync-start` off until verified.
  - Hold OBS upgrades to `33.x` until updating `obs-multi-rtmp` (`0.7.4.5+`, built for Qt `6.11`) together.
- **10 scenes:** `1 Starting`, `2 Camera`, `3 Code`, `4 Demo`, `5 Cohost`, `6 Two guests`, `7 Guest screen`, `8 PRIVATE` (silent, no mic), `9 Ending`, `10 Replay` (the latest live clip next to its X post).
- **Broadcast kit & transition:** Uses the v2 registration-sheet broadcast kit (`background-loop-1920x1080.mp4`, `timer-overlay-1920x1080.png`, `break-overlay-1920x1080.png`, `ending-overlay-1920x1080.png`, and `Scan Wipe` stinger swapping at `217 ms`) plus the local HTML bottom bar (`today.js`) and auto-resetting 5:00 countdown.
- **Cohost & guests:** Reusable private VDO.Ninja room (links stored locally in the show's `_assets/obs/links.txt`; ask Vincent).
- **Merged chat & featured comments:** Social Stream Ninja desktop app (`v0.4.40`) feeding the **Merged Chat** OBS Custom Browser Dock and a transparent **Featured Chat** Browser Source on scenes 2–7 above the bottom bar. Nothing appears on screen until a host clicks a specific comment in the dock; clicking again hides it, and the dock reply bar posts back to chat.
- **Audio & performance:** Single native OBS Limiter (`-1.0 dB`) on the mic so the mixer's hardware DSP handles EQ/compression/gate without audio-buffering stalls; inactive 1080p video loops close and static pages shut down off-scene; `MaxLogs=100`.
- **Stream Deck:** Connects via OBS's built-in WebSocket 5 (`Tools → WebSocket Server Settings`, port `4455`). Update the official **OBS Studio** plugin inside Stream Deck Marketplace if buttons show "Waiting for OBS" (legacy OBS-side `StreamDeckPlugin` removed).
- **Live clips:** four Stream Deck keys (CLIP, REPLAY, POST, SKIP) cut a moment from OBS's 5-minute replay buffer, show it on `10 Replay` and post it on X. Nothing is posted until a host has watched the clip and presses POST. Setup and use: [show.shipshit.dev `docs/live-clips.md`](https://github.com/shipshitshow/show.shipshit.dev/blob/master/docs/live-clips.md). Not used on a live show yet.

## Go-live checklist (before retiring Restream)

1. **Connect Social Stream Ninja once:** open the desktop app, enter the `Session ID` and `Password` from local `links.txt` (ask Vincent), connect YouTube / Twitch / Kick / X live chats, and open **Docks → Merged Chat** in OBS.
2. **Add stream keys:** paste the Ship Sh*t Show YouTube stream key in **Settings → Stream**, and Twitch / Kick / X / LinkedIn keys (+ server URLs for Kick and X) in the **Multiple Output** dock.
3. **Run a 10-minute private YouTube test (extra outputs off):** verify camera, mic, cohost on VDO.Ninja (`5 Cohost` and `7 Guest screen`), `1 Starting` countdown, `8 PRIVATE` silence, `Scan Wipe` transition, clicking a comment in **Merged Chat** to show `Featured Chat`, and `0.0%` dropped/lagged frames in `View → Stats`.
4. **Complete one live Tuesday show from OBS**, then retire Restream.

## Change log

| Date | Change |
|---|---|
| 2026-12-17 | Added OBS + VDO.Ninja + Social Stream Ninja broadcast setup and go-live checklist ahead of retiring Restream. |
| 2026-12-20 | Added live clips: replay buffer, `10 Replay` scene, Live clips dock and Stream Deck keys. |
