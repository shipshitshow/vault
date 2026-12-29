# Editing, captions and broadcast

This is the one source of the edit rules for Ship Sh*t Show recaps, edited videos and Shorts, and for the broadcast scenes. It is the owner's decisions (Vincent), 3 to 14 November 2026, taken from the 261103 recap and the 261111 recap and Shorts. The show repo keeps only build values and script names in `docs/show-prep/edit-style.md` ([source](https://github.com/shipshitshow/show.shipshit.dev/blob/master/docs/show-prep/edit-style.md)) and points here. If the two disagree, this page wins.

Use [identity](identity.md), [tokens](tokens.json), [placement](placement.md) and [inventory](inventory.json) with the actual recording and project. This kit does not replace the selected editor, streaming tool or an existing approved motion project.

How agents work with the owner (approvals, PRs, replies, models), where the files and accounts live and how copy is published are in [agent rules](../production/agent-rules.md), [machines and access](../production/machines-and-access.md) and [publishing](../production/publishing.md). They apply to every edit on this page.

## How this page is changed

- Change a rule only when the owner asks. The owner tells Claude "change rule X to Y"; Claude edits that one line, adds a row to the change log at the bottom, opens a PR and merges it when CI is green. Nothing else changes a rule.
- Every rule carries its date. A rule without a date is a default, not a decision.
- Claude follows the page as written. If a request conflicts with a rule, Claude says so in one line and asks on a card before breaking it.
- The `recap`, `overlays`, `dialogue` and `clips` skills load this page first, so a change here reaches them without editing them.

## The job

Input: the raw livestream recording (one composited 1080p stream, no separate cam tracks), dropped on the Mac Studio. Output per episode, all private until the owner says go:

| Deliverable | Spec |
| --- | --- |
| Recap video | About 15 minutes by default (24 Nov; was about 10). Longer (up to 20) is fine when the story holds; length never beats storytelling (13 Nov). 1080p60 master plus a 720p review proxy. During the edit the agent cuts and shares slices at 720p while they are validated, then rebuilds all of them at 1080p. Finals are always 1920x1080; 720p is for review clips only and is never uploaded (3 Dec, 4 Dec) |
| Chapters, captions, description, tags | From the final timeline, never the full-stream clock |
| 5 Shorts | 9:16, 45 to 90 s each (14 Nov), with covers, titles and descriptions |
| Title | About 45 characters at most, short and radical, in Title Case: every word capitalised (13 Nov). No "[LIVE]" |
| Thumbnails | Hosts at the edges, topic person centred behind them, no title text (11 to 13 Nov). Rules in [applications](applications.md) |
| Tweet | Take first, one real receipt from the episode, link in the first reply (14 Nov). See [Tweet and X copy](#tweet-and-x-copy) |
| X copy | The final video with captions burned in, at full quality, attached to the tweet (13 Nov) |
| Upload | Private, with metadata, only after the owner approves |

## Pipeline and gates

A gate is where Claude stops and shows the owner something before going on.

1. **Ingest.** The raw stays in `~/DeCod3rs/_raws/`. Create `~/content/brands/shipshitshow/projects/<YYYY-MM-DD>_<YYMMDD>/` with `episode.json`, `project.md`, `raw/` (a link, never a copy), `final/` (what gets delivered and uploaded: 1920x1080 finals only), and `work/` (everything else: cuts, renders, review slices, prompts), with `editing/scripts/workspace.py init`. `work/versions` is purged after the episode is published; the retained checkpoints the rebuild command needs (see Files, handoff and housekeeping) are not part of that purge. This layout applies from the next episode (3 Dec); the current episode is left as it is, and 261201 keeps its `out/video` and `out/shorts` folders. Never use the repo's old `editing/projects/`, which is retired.
2. **Transcript.** Local only. Word timestamps. Fix ASR names (Claude, Claude Code, Grok, PHP, Cloudflare, Ship Sh*t Show). Flag every proper noun that cannot be verified; none goes on screen unverified. The flag is an internal working note: it never reaches public copy as a hedge (see Article and post copy).
3. **Drop the dead parts.** The first 30 seconds (a deliberate countdown), greetings, tech fiddling, logistics.
4. **Edit plan and cut map.** The opening line, chapters with source ranges, one animation per idea change, claims to protect. **Gate 1: the owner sees the plan and transcript before any render.**
5. **Rough cut.** Hosts-first two-shot, filler removed, cuts on word boundaries, split edits where they help. Assemble the whole piece before polishing the opening, because later cuts change what the opening must promise (22 Dec); skip this when only the opening is being revised. Then listen to the voice cut once with no picture and fix bad joins and dead spots before step 6, so no graphic is there to hide one. If nobody can listen, run the cut audit and report that nobody has listened.
6. **Motion.** Build each planned animation, matte the hosts, lay the graphics in the visible zones, measure coverage.
7. **Sound.** Music bed, SFX, split edits, loudness.
8. **Chapter 1 sample. Gate 2:** the owner reviews chapter 1 with music and motion before the rest is rendered. Skipped only when the owner has approved the same recipe earlier in the series.
9. **Chapter review. Gate 2b:** the cut is split at its chapter boundaries into one 720p clip per chapter (`ch1-<slug>.mp4`, and so on). The owner reviews and gives notes chapter by chapter. Review starts with the intro. A fix re-sends only the chapter clips it touches, plus any chapter a changed beat falls in. The full render waits until every chapter is approved.
10. **Full render and checks.** Probe, loudness, SAR and DAR, caption sync, filler at cut edges, subscribe asset and end screen.
11. **Shorts.** Plan first: candidate takes with source ranges, and one layout example. **Gate 3: the owner approves the Shorts plan before a batch is cut.**
12. **Final export sign-off. Gate 3b:** a named human watches and listens to the complete export and explicitly approves that revision before delivery. Record the reviewer, approval reference, timestamp and export SHA-256 in the delivery manifest. A changed export goes back through this gate.
13. **Package.** Title, description, chapters, tags, Shorts copy, the tweet and the burned-caption X copy.
14. **Upload private with metadata. Gate 4:** nothing is scheduled or made public without the owner's OK on a card. Each Short sets the full episode as its Related video once it is live.

Render success is not review. Report technical checks separately from whether anyone has watched and listened; nobody has listened unless the owner says so.

Record when the recording is available to edit and when the first complete cut is ready for review. Measure time to first cut from ingest to that reviewable cut, and time to approved final from ingest to Gate 3b. Keep earlier chapter samples separate.

## Shared template (Shorts and recaps)

Shorts and recaps (and every other edited video) use one design template (Vincent, 2 Dec 2026, on the 261201 Shorts and recap). Every value below lives once in the show repo's `editing/scripts/template.py` ([source](https://github.com/shipshitshow/show.shipshit.dev/blob/master/editing/scripts/template.py)); the Shorts scripts and the recap scripts import it and the pixel break from `editing/scripts/transitions/pixel.py`, never a copy. A change to a value changes this table, its change-log row and `template.py` in the same pull request.

| Element | Rule | Value in `template.py` |
| --- | --- | --- |
| Opening | The background plate (charcoal grid, red asterisk, no text) held about 0.2 s, then the pixel break reveals the first shot over 0.5 s. The animation is the one built in the week of 24 Nov (`pixel.py open`, wall style): fine-tune only, never swap it | `OPEN`: wall, hold 0.2, dur 0.5, seed 261124; direction top right on 9:16, right on 16:9 |
| Transitions | Raw hard cuts within the same idea or the same speaker. The pixel break is the only transition, at the opening and at chapter changes. No red slash, no sweeps, no title cards | `OPEN` (same break) |
| Cutaways (T1) | Shorts and Recaps: full-size brand-charcoal (`#0D0D0D`) grid animation laid straight over the frame, hard cut in and hard cut straight back to the sharp speaker (9 Dec 2026; retires the 2 Dec sigma 28 T1 blur). Keep cutaways snappy (**1.5 to 3.0 s max**, entry/reveal **under 0.5 s**, payoff hits immediately on the spoken beat — never linger while the speaker continues behind it). In Shorts, karaoke captions and the red asterisk stay on top. When hosts stay on screen with a behind-host animation in Recaps, see [Animations, recap](#animations-recap) | `CUTAWAY` `"charcoal"`, `CUTAWAY_PACE` (`1.5–3.0 s`, `<0.5 s` reveal), `BLUR_SIGMA` `0` |
| Captions | Bold uppercase, at most 3 words a chunk, white with the spoken word in red `#E83B3B`, wherever the piece has captions | `CAP_MAX_WORDS` 3, `RED` |
| Asterisk | Colour is set per format: **red on Shorts, white on recaps and every other 16:9 edited video** (Vincent, 2 Dec). The unmodified master of that colour, top right in every layout. 9:16: 120 px, centre x820 / y460. 16:9: 96 px at x1120 / y64 on 1280x720 (144 px at x1680 / y96 on 1920x1080), the 16:9 row of [placement](placement.md) | `AST_COLOR`, `asterisk_file()`, `AST_9x16`, `AST_16x9` |
| Music | "On The Flip" as a flat bed at -40 dB from 0 s (under the opening plate), 0.4 s fade in, 3.3 s fade out, no ducking. Each piece of an episode starts at its own point in the track so neighbouring pieces never open on the same bars | `MUSIC`, `music_offset()` |
| Push-in | Slow push-in on long single-speaker runs in recaps: 0.0035 of scale a second, capped at 1.10. The only zoom on people | `PUSH_IN` |
| Loudness | About -14 LUFS integrated, true peak at or below -1.5 dBTP on the encoded file | `LOUDNORM`, `TP_MAX` |

## Recaps and edited videos (16:9)

**One edited episode, no recap (Vincent, 29 Dec 2026).** Each episode gets one edited long-form video, built around one topic that Vincent and Mitchell discuss. There is no separate recap. Wherever this page says "recap", the rule applies to that edited episode.

| Rule | Detail | Decided |
| --- | --- | --- |
| Hosts first | The default shot is Vincent left, Mitchell right, a steady 50/50. In screenshare stretches, rebuild the 50/50 from the cam tiles (static crop, no zoom). Hosts on screen at least 80% of the runtime | 11 Nov |
| Calm cutting | Adult pacing. No micro-cuts under about 0.5 s; cuts closer than 2 s apart are merged. No jumpy cutaway churn | 11 Nov |
| Hard cuts only | Raw hard cuts within the same idea or speaker. No fade to black, no dissolves, no alpha fades on overlays. The one transition is the pixel break, at the opening and at chapter changes (see Shared template); no red slash, no sweeps | 3 Nov; 2 Dec |
| No text cards | No title cards, no topic-label cards between segments, no topic label on screen | 3 Nov |
| No zoom on people | Zoom on screen content only, and only on a proving number or a specific point. The one exception is the slow push-in on long single-speaker runs (see Shared template) | 4 to 5 Nov; 2 Dec |
| Key-stat punch-in | When a host says a proving number (views, impressions), punch in about 4x on the stat on screen, a fast eased push timed to the spoken word, hold, then hard cut back. Never on people | 11 Nov |
| Keep the context | When a host shows a page to say who someone is, keep it with name and employer in frame. Never cut a sentence mid-thought | 11 Nov |
| Misclicks | Cut any clip that starts to play and is unusable | 12 Nov |
| Colour | Measured and corrected per recording from its own footage, automatically: exposure and white balance only, no fixed look, the shared screen is not touched, the original stays untouched in `raw/`. A numeric skin-tone guard compares the same source time in raw and graded and rejects the grade if either host drifts beyond a small tolerance. Until the guard has passed on one episode the owner approved, recaps and Shorts are cut from the ungraded raw, and the graded copy is renamed so the build scripts never pick it up. Tool: `editing/scripts/grade/` in the show repo | 14 Nov; 4 Dec (the 261124 grade turned Mitchell orange) |
| Dialogue cuts | Drop back-channels ("yeah", "exactly", "mhm") and restarts. Keep every qualification or opposing view that changes the answer | 3 Nov |

**Story (Vincent, 28 Dec 2026).** A recap makes one argument the viewer can follow step by step. It is not a list of good moments in recording order. Settle this in the edit plan, before Gate 1:

1. Read the whole transcript and list the claims, disagreements, stories, demos, changes of mind and results, with timestamps.
2. Pick the one question the best moments answer. Good moments that do not serve it are left out and listed as Shorts candidates.
3. Write the argument as a chain, using only what was said: "A is true, therefore B, but C, so D." Remove any step the chain does not need.
4. Order the chapters along it: the opening, why it matters to the viewer, why it is true with the best proof, two to five points that each build on the one before, the strongest objection really raised, what to do now, then a return to the opening idea before the goodbye. Give a first real answer to the title before the middle.
5. In the cut map, give each range its step in the chain, its first and last words and the reason to keep it. Mark every range moved out of recording order; a move is allowed only when the meaning stays true to its context.
6. If a step is missing, say so at Gate 1 and suggest one short line for a host to record. Never fill the gap with a text card or join separate answers into a stronger claim.

**Opening (11 Nov).** No greeting, chit-chat or filler. Open on the strongest lines from anywhere in the transcript (the central question, the bold answer, the counter-argument), not the chronological start. The first sound is a word, never "hmm", "uh", "yeah" or "so". No cut starts or ends on a filler word; a mid-sentence "um" is hidden under a planned cutaway or cut. The first sentence is the viewer promise (a claim plus the stake, under 15 seconds). Then 30 to 45 seconds of the 50/50 before any screenshare, with the first useful point by about 45 seconds. No subscribe ask before the first payoff. On a topic board, `## Cold Open` means the on-air first sentence.

**Ending (12 Nov).** Keep the hosts' real goodbye from the end of the stream, ending on a natural laugh or wave. Never a flat black card with an asterisk and "SUBSCRIBED". The last 10 to 12 seconds leave clean space for YouTube's end-screen elements (a video slot and a subscribe circle). The end screen is part of every recap and comes from the outro template below.

**Subscribe asset (12 Nov).** The real subscribe asset plays at about 2:00 and in the end screen.

**Chapters.** From the final timeline. The first at 0:00, at least three, each 10 seconds or more apart.

## Motion design

- **Built with Claude, not Codex (11 Nov).** HTML and SVG with GSAP, rendered frame by frame, at the quality bar of `yihui-dev/awesome-opus5-5-videos`. One animation per idea change, planned before rendering. The renderer is Playwright with Chromium or Brave. HeyGen's HyperFrames (Apache-2.0) can also render transparent MOV and WebM; it is an allowed alternative, not the default.
- **Integrated, not overlaid (11 Nov).** Matte the hosts with Apple Vision person segmentation (`editing/scripts/matte/` in the show repo). The layer order is plate, then motion, then the hosts on top.
- **Build for the shot (19 Nov).** Design motion against the actual camera frame. Rebuild any full-frame artwork as independent elements on a transparent canvas before placing it over footage. Keep sourced photos as separate elements and integrate them into the animation.
- **Visible zones only (12 Nov).** The key element of each beat sits above the heads, on the centre seam, or at the edges. Measure how much of it the host matte covers. More than 15% means move or rescale it. If a beat cannot read behind the hosts, put it in front, clear of faces.
- **Motion from the first seconds (12 Nov).** No static opening. In a recap the first 30 to 60 seconds carry the most animation (2 Dec).
- **No zoom or scale on the hosts** (except the slow push-in, see Shared template). Brand colours only: charcoal, white, red `#E83B3B`. Generated art has no text, no faces and no logos, and is logged in the episode's `assets/manifest.json` with prompt, tool, date and rights.
- **The Claude pixel mascot (11 to 12 Nov)** animates over the Claude jokes, kept off faces, in front of the matte when it interacts with a hand (track the fingertip).
- **B-roll** is planned at least once a minute of talking. Real screen captures stay still.
- **Land the action, not the cut (22 Dec).** Start a graphic early enough that its key movement lands on the spoken word, inside the existing cutaway length and reveal limits. If the word is over before anything moves, start earlier. Does not apply to a static graphic.
- **Keep the main element in place (22 Dec).** When one graphic follows another, or shows before then after, the main element keeps its position and size so the viewer sees the change. Does not apply when the subject changes.
- **Counters finish on the number (22 Dec).** The count starts just before the host says the figure, lands as it is spoken, and holds the final figure until the cut. If there is no room to hold it inside the cutaway limit, show the figure static.

### Animations, recap

Vincent, 2 Dec 2026 (261201 recap); room background and full-size cutaways updated 9 Dec 2026 (261208 A/B review).

- **Two clean modes, zero background blur.** Use either (1) **behind-host animations** when the hosts stay on camera, or (2) **snappy full-size 16:9 charcoal-grid cutaways** (1.5 to 3.0 s max, `<0.5 s` reveal, hard cut in and straight back to the hosts — same rule as Shorts cutaways above) so the viewer is never waiting behind a lingering graphic.
- **Behind the speaker (0 blur / 0 dim, 9 Dec 2026).** The animation fills the frame behind the person talking, where the 16:9 picture has room. The live room behind the matted hosts stays **100% sharp with no blur and no brightness dim** (`BEHIND_BLUR_SIGMA = 0`, `BEHIND_ROOM_DIM = 1.0` in `template.py`); dark-glass B-roll cards and drop shadows provide all separation. Never a card or panel over the speaker's face.
- **Layer order (behind-host).** Sharp live room, then the animation, then the matted speaker at full colour, then the name tag and the white asterisk.
- **The first 30 to 60 seconds are animation-heavy**, so the viewer stays. Later beats are fewer, one per idea.
- **Where there is no room behind a speaker** (a multi-box call layout), either use a snappy full-size charcoal cutaway (1.5 to 3.0 s) or place the graphic on the sharp shot clear of the faces.
- Keep the animation clear of the asterisk box. Words and figures on screen match what the speaker says at that moment.

## Transition

The show transition is the pixel break (2 Dec 2026), at the opening and at chapter changes only; within the same idea or speaker the cuts are raw and hard. See Shared template. The red slash (13 Nov) is retired: it is no longer used between chapters or idea changes. Its master stays in `~/content/brands/shipshitshow/_assets/transitions/stinger-standard.mov` for old projects only.

**Pixel opening (Vincent, 2 Dec 2026, on the 261201 Shorts).** Every recap and every Short opens on the show's background plate (charcoal grid with the red asterisk, no text), held about 0.2 s, then broken into pixel chunks over 0.5 s to reveal the first shot, so the video is running at about 0.7 s. It is the pixel animation built in the week of 24 Nov (`editing/scripts/transitions/pixel.py open`, wall style, defaults unchanged): fine-tune details only, never swap the animation. No title card, no text on the plate and no sweep transition at the open. The music bed starts at 0 s under the plate; the voice starts after the hold. The same break is the chapter transition (Shared template, 2 Dec).

## Outro and end screen

Built from the template in `~/content/brands/shipshitshow/_assets/outro/` (`src/build_outro.py --src <episode.mp4> --ss <goodbye start> --dur 12`). The goodbye footage eases from full screen into a framed panel on the brand backdrop; the real subscribe pill plays; the right column stays empty for YouTube end-screen elements; the canonical asterisk is small and top-right. Per episode, only the goodbye range changes.

## Audio

- **Music bed (12 Nov).** Real, rights-safe, instrumental, no vocals, no synthesized drone. A flat bed at -40 dB from the first frame (0 s, under the opening plate), 0.4 s fade in, no ducking, no drop-outs and no lifts, continuous across chapter boundaries, with a per-piece start point in the track (Shared template, 2 Dec; replaces about 28 dB under the voices, ducked, 12 Nov). Track: "On The Flip" (The Grey Room), YouTube Audio Library, attribution not required, downloaded 2026-11-12, file in `_assets/music/` with a `LICENSE.md`. The bed is the same on every episode until the owner changes it.
- **SFX.** Our own short UI sounds, one family: a soft whoosh on a beat's entry, a light tick or pop on key hits. About 4 dB below the first approved level, never over a word, no cartoon boings. Every effect needs a visible hit: play the effects alone against the picture and delete any with no matching movement, and put a whoosh's loudest point where the movement is fastest (22 Dec). When the same tick repeats close together, vary its pitch by up to one semitone, except on a deliberate counter (22 Dec).
- **Split edits (J and L).** At turns and reactions the audio may lead or trail the picture by 0.3 to 0.8 s, with a few frames of audio crossfade. The picture stays a hard cut. Never mid-word, never to hide a changed claim, never into the transition. Used where it helps, not on every cut.
- **Pauses (22 Dec).** After removing a pause, compare both versions. Put it back if the line now means something else, or if a joke or honest moment falls flat. A pause that is only a restart or a search for words stays out.
- **Cleanup.** High-pass at about 80 Hz; denoise only if the room floor needs it.
- **Voice.** After cleanup the voice is brought to a reference level measured from the recording itself, then compressed and de-essed, automatically, before the master. This is a default, not an owner decision: it was added on 14 Nov 2026 after the owner asked which editing steps were missing, and the values were set by meter and have not been confirmed by ear. The step and its values live in the show repo's chapter runner (`editing/scripts/chapters/`) and Shorts finalize step (`editing/scripts/shorts/finalize.py`).
- **Master.** About -14 LUFS integrated per chapter and true peak at or below -1.5 dBTP, by riding the voice, not the music.

## Captions

Sidecar SRT from the final timeline. Fix grammar, spelling and ASR names even where it no longer matches the voice word for word. Verify sync by re-transcribing the final audio; sample five words per piece, with the offset under 0.1 s. A coloured word must not change a claim's meaning.

**Full stops (owner, 19 Nov 2026).** Omit sentence-ending full stops and ellipses from visible captions. Preserve dots within filenames and model numbers, such as `CLAUDE.md` and `4.6`.

## Shorts (9:16, 1080x1920)

The layout below is the full-bleed layout Vincent asked for on the 261201 Shorts (2 Dec 2026). It replaces the stacked two-host layout of the approved 261111 Short 01 v2 (12 Nov).

| Element | Rule |
| --- | --- |
| Selection | One hot take or founder lesson that gives the viewer value (29 Oct). Never a feature walkthrough, product compliment or install demo (those can go to LinkedIn as they are). Spread the Shorts across different topics of the episode, at most about two on one story. Host opinion stays phrased as opinion, a lesson rather than a sales pitch. A claim that belongs to a guest is held until they confirm it, with the reason in `HOLD.txt` |
| Open and length | Opens with the pixel opening (see Transition, 2 Dec): plate with the asterisk, then the pixel break, about 0.7 s in all. The take is in the first 2 seconds after it, strongest line pulled forward. Clean held ending of about 0.7 s after the last word. 45 to 90 seconds (14 Nov; was under 60). First line makes sense to a stranger: never start on "and", "but", "because", "that's why", "so" or an "it" with no subject |
| Layout | Only the active speaker, full screen: a 9:16 window of their camera fills 1080x1920 (2 Dec). No black or charcoal band, no zoom, nobody cut in half. Hard cut when the speaker changes. Captions on the video (about y1180; about y1320 with the low-face override). When the host stays on screen, the speaker stays 100% sharp (`0` blur) and any supporting b-roll card sits clear of the face (below the captions, at 15% matte coverage or less). For cutaway beats, hard cut to a snappy full-size 1080x1920 brand-charcoal grid animation (`1.5–3.0 s` max, `<0.5 s` reveal, karaoke captions and red asterisk on top) and hard cut straight back to the sharp speaker (9 Dec) |
| Title | Instagram Reel titles and YouTube Short titles are both 3 to 5 words, radical, never a full sentence (3 Dec, 4 Dec: Reels and Shorts are the same rule). Title Case follows the recap title rule; the YouTube 100 character limit stays the hard ceiling |
| Dynamics | Faster cuts than the video, more b-roll, mascot beats, the same SFX family and music bed at the same levels |
| Captions | Bold uppercase, at most 3 words per chunk (15 Nov, Shared template), white with the spoken word in red `#E83B3B`, timed per word. No title text on the video. Never end a chunk on a weak word |
| Asterisk | The red master, unmodified, 120 px, top right at centre x820 / y460 in every layout, the full-bleed layout included (15 Nov, confirmed 2 Dec; was x940 / y290, under the header chips and clipped by the right edge). Never redrawn, resized or moved per Short |
| Safe zones | Captions inside x48-888 / y288-1248, centred on x468 (full-bleed about y1180; older full-frame y1056; stacked on the seam). Asterisk, b-roll, mascots and pops inside the graphics safe box x48-888 / y400-1248. In the full-bleed layout the low-face caption (y1320) and the b-roll card (from about y1250, y1385 with the override) sit below the y1248 line: check them on a phone before publishing (see Known gaps). Numbers and reasons in [placement](placement.md) |
| Animation format | From the next episode (week of 22 Nov 2026), animations are made natively per format: a 9:16 version inside the Shorts safe box for Shorts and a 16:9 version for the long video, never a shrunken 16:9 clip in a Short. 261111 is not rebuilt |
| Technical | SAR 1:1 and DAR 9:16 on every export. Re-transcribe the final audio to check joins. -14 LUFS integrated, true peak at or below -1.5 dBTP (14 Nov; was -1) |
| Cover | Custom cover on every Short: host close-up looking at the viewer plus the subject person, the red asterisk (red is the rule on all Shorts covers, 13 Nov) at x880 / y345, 120 px. The expression matches the topic's mood (12 Nov). Real logos and real profile pictures only, never generated. Layout rules in [applications](applications.md) |
| Destination | Main channel. The clips channel is kept but not maintained. Every Short sets the full episode as its Related video and links it in the description once the episode is live |
| Order | A plan and one layout example before any batch is recut |

The edited-video asterisk is the white master, top right, at the 16:9 row of [placement](placement.md): 96 px at x1120 / y64 on 1280x720, 144 px at x1680 / y96 on 1920x1080 (Vincent, 2 Dec: Shorts are red, the recap is white; it replaces the red set earlier the same day and the older white on dark, black on light). Thumbnails keep their own colour rule in placement. A recap is an edited video even when its footage came from a livestream. There is no persistent watermark over screen shares.

## Tweet and X copy

For a native recap on @shipshitdev, deliver one post, the video and a separate first reply. Vincent schedules it himself.

- **Post.** Lead with what changed for us. Give one concrete example from the conversation, then name the tools or the payoff. Keep it to three short beats in the hosts’ voice. Drop the runtime, editing notes, attachment announcements and generic calls to watch.
- **Evidence.** Check any quote against the recording. Use the speaker’s exact words or paraphrase without quotation marks. Preserve Vincent’s final text and line breaks verbatim. Flag discrepancies separately.
- **Link and scheduling.** Keep the YouTube link in the first reply for when the video is public. Record a manual schedule confirmation in the handoff and stop. Never queue a second announcement in Genfeed. Any agent publishing or scheduling still requires the owner’s OK on a card.
- **Video.** Keep the clean YouTube master and its SRT separate. Burn the shared caption design into the full-quality X copy at the master’s resolution and frame rate. Use one to three uppercase bold words, white with the current word in red (#E83B3B), a dark outline and shadow. Align each word to the finished edit. If only phrase times exist, align the audio first. Never substitute plain subtitles or guessed word times.
- **Before handoff.** Preview the actual composite on speech, a screen share and a shot with a logo or lower third where present. Check the moving red word, white neighbours, legibility and clearance from faces, labels and graphics. Adjust the placement for conflicts. Check five spoken words per chapter against the encoded file within 0.1 seconds and confirm the audio matches the approved edit.

## Article and post copy

Decided by the owner on 3 Dec 2026. This covers articles, posts, descriptions and captions written about an episode, apart from the tweet standard above.

- **Assertive and attributed.** State the claim plainly and say whose it is: "Vincent says ...", "the guest said ...". A host opinion stays phrased as an opinion, with the host named.
- **No "unverified" hedging.** The words "unverified", "reportedly", "allegedly" or "apparently" do not appear as a hedge in public copy. "Unverified" is only an internal flag (transcript step, `HOLD.txt`, the credits file).
- **A claim that cannot be attributed is cut, not hedged.** If a claim belongs to a guest and the guest has not confirmed it, it is held or left out until they do (see Shorts, Selection). It never ships softened.
- Nothing is posted or scheduled without the owner's OK on a card.

## Livestream scenes and broadcast

Faces, dialogue and readable demos take priority. Use the exact standalone six-arm asterisk and modest names. Livestream signatures are red. Use the canonical top-right token placement and [format-specific safe margins](thumbnail-safe-zones.md) for thumbnail and slate exports; verify broadcast camera, caption and UI placement in the actual scene. No extra dot, waves or boxed mark.

At 1920x1080, use the proportionally scaled 144x144 signature viewport at x1680 / y96 for a 1920x1080 thumbnail or slate, with equal 96 px top and right clearance and a narrow partner strip only when required. These are house starting values, not platform guarantees. Check the actual camera, caption and UI and screen readability; do not copy coordinates from a board.

| Scene | Composition | Check |
| --- | --- | --- |
| Two hosts | Balanced cameras, compact names and signature | Faces stay large; no oversized header |
| Solo | Camera fills useful frame | Labels avoid face and microphone |
| Screen share | Product dominates; small host cameras alongside | Real product text readable |
| Guests | Native layout for actual source count | All active people and names preserved |
| Starting / ending / break | Full name, approved still, concise state | No invented start time or countdown |
| Partner | Supported read or demo, one CTA | Approved logo, exact URL, accurate disclosure |

The first 30 seconds of a stream are a deliberate countdown before going live; remove it from the replay and the recap. A draft Restream kit (looping background, timer overlay, break and ending overlays, a slash transition clip, a 512 px red logo) is in `_assets/restream/`. Restream shows one overlay at a time with a manual Show and Hide, so a transition cannot fire on a scene change, and a video graphic plays without audio. Recheck [Restream graphics](https://support.restream.io/en/articles/8540835-add-graphics-to-your-stream-in-studio) before relying on it.

If company logos and URLs stay on air, use a narrow optically balanced strip and keep captions above it. Company names in a brief are not approved logo files. Do not put a large sponsor panel on every recap or Short. Private on-air concepts are not distributed. Build each scene from actual footage and editable layers.

## Files, handoff and housekeeping

Separate background, transparent overlay, mark, captions and audible media. A JPG cannot provide transparent camera windows. Never crop a board into a logo master or flatten an entire edit into one generated frame.

New motion needs frame rate, duration, codec, alpha, transition-point and playback receipts in its own manifest. Render success is not a watch-and-listen review.

Media lives only in `~/content` on the Mac Studio (episodes in `brands/shipshitshow/projects/`, shared assets in `brands/shipshitshow/_assets/`, experiments in `_labs/shipshitshow/`). One copy of everything; no archive or backup copies in other places. Thumbnail masters live on S3 under `masters/{livestreams,videos,shorts}/<id>/`. Native projects, recordings and large renders stay out of the repos. Clean up temp files, scratch clones and worktrees. Record kit revision, logo hash, fonts, caption style and approved deviations with the edit.

Vincent cannot play local files in the app: every render goes into the thread as a playable 720p copy (under 90 MB) or a private artifact, per chapter for the long video. An agent never loads rendered images or video frames into its own context to inspect them; it checks renders with probes and the checks listed on this page.

Validate one piece before the batch: one Short, one slice or one chapter first, then the rest, then save the process here so the next episode is fast. Show test clips before a full render. Do not redesign an approved element; fine-tune only what the owner names (2 Dec).

Follow [editing handoff](../production/editing-workflow.md), [overlay](https://github.com/shipshitshow/skills/tree/master/overlays), [dialogue](https://github.com/shipshitshow/skills/tree/master/dialogue), [recap](https://github.com/shipshitshow/skills/tree/master/recap) and [library](https://github.com/shipshitshow/skills/tree/master/library) contracts.

For FFmpeg, preserve the cut map, pinned source files and assets, tool versions, and the exact rebuild command with the project. Identify any retained checkpoints the command needs. Rebuild in a clean output directory and record the matching SHA-256 before delivering the export.

## Recap cutting checks and housekeeping

Owner feedback on the 261124 recap (25 Nov 2026) and the Shorts review, recorded 4 Dec 2026.

- **Scan the plan first.** Before cutting, scan every planned range for sneezes, coughs, a host off camera, resets, tweet hunts and screenshare layouts. A range that holds one is cut out of the plan, not left in.
- **Place cuts from the raw audio.** Measure each cut against the raw audio envelope (silence of at least 0.3 s on both sides) and leave 0.25 s of room tone. Whisper word times run late and ASR of a render misreads product names, so neither confirms a cut or a name. Take a contiguous raw stretch rather than splicing mid-sentence; no gain ramps, ducking or long fades touching words.
- **Plain cuts in the intro.** Every cut inside the intro, cold open to welcome included, is a hard cut. The pixel break is only the opening and chapter starts.
- **Overlays in recaps.** No big logo pops over hosts or shared screens. Stat pops only where they cover no face, lower third or screen content; check them frame by frame. A terminal prompt bar with the Claude mascot appears only where a host really describes prompting or running an agent, with the real instruction as spoken, and stays rare.
- **Hosts-only streams** keep the original 50/50 two-shot, rebuilt from the cam tiles on screenshares. Speaker close-ups are for guest shows (three or more people) or when the owner asks. Never crop a host tighter than the half.
- **Outro.** The end screen is the branded one built by `_assets/outro/src/build_outro.py` to match the 19 Nov recap, with the real goodbye in the panel. Never a generic template or a flat card.
- **Fast fixes.** To fix one segment, re-encode only that segment and join the untouched rest with ffmpeg stream copy. Give a real step and minute count, never an ETA of 20 minutes or more.
- **Files.** All renders, versions and stills live in the episode's project folder, never on the Desktop. One flat `_review` folder per batch (for Shorts, the latest 720p of each Short, nothing else). Keep only the current version of a preview. When a render is ready, open its folder in Finder on the Studio with the file selected, and never move or reopen windows while the owner is watching.
- **Honesty.** If an earlier claim about a fix was wrong, say so plainly and show what was checked.

## Known gaps

- The chapter-by-chapter runner exists for plain cuts (`editing/scripts/chapters/` in the show repo: `plan`, `chapter <n>`, `all`, `stitch`; one 720p clip per chapter, only changed chapters re-render, the pixel break between chapters, the outro joined with a hard cut). Since 2 Dec (show PR #288) `stitch` joins chapters with the pixel break from `transitions/pixel.py` (chunks, 0.36 s, direction right) instead of the retired red slash. Since 2 Dec (show PR #289) it reads music and loudness from `template.py` like every other edit: the flat -40 dB bed with no ducking, a 0.4 s fade in on the first chapter, and two-pass loudnorm to -14 LUFS. It needs numpy in the Python that runs it. A chapter may carry an optional `motion` list in `chapters.json` (b-roll overlay or cut-away, mascot at a corner, layout switch to a named closeup or two-up, keyword pop in white or red); `plan` validates it against the rules on this page (overlaps, out-of-range times, missing assets, nothing over faces, the 5% safe margin, the asterisk box, the lower-third band, no zoom on people without the owner's approval on the layout) and chapters without it render as before. It does not yet do a host matte, J/L split edits, the music lift under the goodbye or independent caption sync; those still come from the per-episode plan scripts. Motion was checked on still frames of one 36 second slice of 261111 only: the animation (slide in and out, pop scale) was not watched and no audio was heard; the faces rects that keep overlays off the hosts are written by hand per layout, not detected. Only dry-run on 261111 so far, never listened to on a real episode.
- `tsrct` (Tesseract) is not installed on the Studio; the 261111 edit was built with ffmpeg and the scripts.
- The 261111 end-screen backdrop was never code; the template matches it by look, not by pixel.
- The Restream kit is a first draft and waits on the owner's check in Restream Studio.
- `editing/scripts/shorts/solo.py` in the show repo builds the full-bleed Shorts layout (show repo PR 285), with `mix.py` for the music bed and the b-roll card. The card under the captions and the low-face caption at y1320 sit below the y1248 safe line and have not been checked on a phone yet. The 261201 Shorts were rendered with it; nobody has watched them on a phone.
- `editing/scripts/shorts/stacked.py` in the show repo builds the older stacked two-host Shorts layout (seam captions, red asterisk, hard cuts, `--still` check). Only one 25 second Short from 261111 was rendered with it, and nobody has listened to the audio. Its true peak after AAC measured -1.4 dBFS against the -1.5 dBTP rule (the `finalize.py` chain); that is open. It does not place animation or b-roll, and `build.py` there still builds the 261103 single-speaker layout.
- A take-picker exists (`editing/scripts/takes/pick.py` in the show repo): it scores the transcript with the `clips` rubric heuristics and writes ranked candidate Shorts with source ranges and a `segs` fragment for `short.json`. It reads text only, so it cannot judge delivery, does not map takes to the planned Short cards or report which planned Shorts were said, and has only been run on the 261111 transcript. The owner still picks the Shorts at the gate, after listening.
- A revisions log and a b-roll credits file exist (`editing/scripts/revisions/revlog.py` in the show repo): `add` appends a hash-chained record (source and output hashes, loudness, an EDL summary) to `out/revisions.jsonl` and renders `revisions.md`; `diff` compares two versions; `credits` writes `credits.md` from per-clip sidecars. A clip is credited only with a creator and a licence (or `original: true`), otherwise it prints as UNVERIFIED. The 261111 scratch run listed 9 b-roll clips, 0 credited, 9 UNVERIFIED, because no episode has sidecar metadata yet. The EDL reader is generic and has not been run against the trimmer's real output. The kit revision, logo hash, fonts and caption style are not recorded by the script, so that part of the rule above is still by hand.
- The 3 Dec episode layout (`episode.json`, `project.md`, `raw/`, `final/`, `work/`) is not built yet: `editing/scripts/workspace.py init` in the show repo still creates `raw/`, `out/` and `prompts/`, the chapter runner, the dual render and `revlog.py` still write under `out/`, and `package/check.py` checks Short titles only against YouTube's 100 character limit, not the 3 to 5 word rule. Until they change, the scripts follow the old paths and these rules are the target.
- A Short's Related video and its "Full episode" link are set by hand after publish.
- [Placement](placement.md) still shows the 5 Nov Short video layout (the Frame row) next to the 2 Dec full-bleed layout on this page. A note there marks the superseded row; its asterisk row now matches this page (top right, centre x820 / y460, fixed 4 Dec).
- The `clips` skill named at the top of this page lives in the show repo's `skills/`, not in the public skills repo linked above, and its layout section predates 12 Nov.

## Proposed, not decided

Nothing in this section is a rule. The [14 Nov editing automation audit](../_admin/docs/audits/2026-11-14/editing-automation-audit.md) holds the detail and records what the owner decided on 14 Nov.

- Automation for the next episode: matching picked takes to the planned Short cards, the rest of the chapter runner layers (host matte, J/L split edits, music lift, caption sync), a cut audit (now built: `editing/scripts/cutaudit/audit.py`, reports only, never applies its nudges, nobody has listened to a flagged join yet), a package check (now built: `editing/scripts/package/check.py`; it validates a package but does not generate title options, tweet drafts, descriptions or chapters).
- Ideas from the ForwardEditor study: one standing brief per episode, a syllable-to-waveform cut audit (built, see above), a privacy sweep before upload (now built: `editing/scripts/privacy/sweep.py`, review the flagged ranges before upload). (Versioned outputs with a revisions log and b-roll credits now exist, see Known gaps.)

## Change log

- 2026-12-29: one edited long-form video per episode replaces the recap (Vincent). The recap rules now apply to that video; no build value changed.
- 2026-12-28: story rule added for recaps (Vincent): one question and one step-by-step argument, settled in the edit plan before Gate 1. A matching note for explanations on air is in [show preparation](../production/show-preparation.md). No existing rule or value changed.
- 2026-12-22: eight edit rules added (Vincent, approved on a card, from a study of an editor's public post and its 22 linked tutorials and breakdowns). Pipeline step 5: assemble the whole piece before polishing the opening, and listen without picture before motion. Motion design: land the action on the word, keep the main element in place, counters finish on the number. Audio: every effect needs a visible hit, vary repeated ticks, put a pause back if removing it changes the meaning. No existing rule or value changed.
- 2026-12-17 — Applied the shared caption design to native X recaps and recorded the copy, preview and manual scheduling checks from 261215.
- 2026-12-09: cutaways and behind-host background (Vincent, from the 261208 visual A/B test): retired the 2 Dec sigma 28 T1 cutaway blur (`CUTAWAY = "charcoal"`, `BLUR_SIGMA = 0` in `template.py`). Cutaways in both Shorts and Recaps now hard-cut to snappy full-size brand-charcoal (`#0D0D0D`) grid animations (**1.5 to 3.0 s max**, **under 0.5 s** reveal/entry, hard cut straight back to the sharp speaker so the viewer never waits behind a graphic; karaoke captions and the red asterisk stay on top in Shorts). Recap behind-host animations now keep a **100% sharp live room (`0` blur / `0` dim)** behind the matted hosts (`BEHIND_BLUR_SIGMA = 0`, `BEHIND_ROOM_DIM = 1.0`), relying on dark-glass cards and drop shadows for separation.
- 2026-12-04: memory and vault sync (Vincent, via the coordinator), 13 contradictions settled on cards. Recap default length is about 15 minutes (24 Nov, was about 10). Review slices are cut at 720p during the edit and all rebuilt at 1080p after validation. Colour: per recording and automatic, with a skin-tone guard, and the ungraded raw is the source until the guard has passed on one approved episode (the 261124 grade turned Mitchell orange). Reel and YouTube Short titles are the same rule, 3 to 5 words. The Audio master line now reads -14 LUFS, matching the shared template and the code (was -14.5). New section with the 261124 cutting checks and housekeeping. Slow push-in, Shorts length (45 to 90 s) and one thread per area confirmed unchanged.
- 2026-12-03: thumbnail host expressions confirmed by the owner on a card: expressive and excited, never with a wide-open mouth. The memory-export line "closed mouth or a small smile" is removed from applications.
- 2026-12-03: agent rules export (Vincent, via the coordinator). The standing rules held in one Claude account's project memory now live in the vault: [agent rules](../production/agent-rules.md), [machines and access](../production/machines-and-access.md), [publishing](../production/publishing.md) and the root `AGENTS.md`. On this page: Shorts selection (value first, spread across topics, at most about two on one story), chapter review starts with the intro, agents never load rendered images into context, and validate one piece before a batch. No existing rule changed.
- 2026-12-03: episode folder, Reel titles and copy (Vincent, via the coordinator): the episode folder is `episode.json`, `project.md`, `raw/`, `final/` and `work/`, with `work/versions` purged after publish; it applies from the next episode and the current one is untouched (pipeline step 1; the scripts do not build it yet, see Known gaps). Reel and Short titles are 3 to 5 words, radical, never a full sentence (Shorts table). New Article and post copy section: assertive and attributed, no "unverified" hedging. Finals always 1920x1080 and 720p for review only were already recorded above; a note in placement marks its 1280x720 row as the review and thumbnail size.
- 2026-12-03: final resolution (Vincent, on the 261201 recap): review slices and chapter clips stay 720p; every final export is always 1920x1080 and nothing 720p is uploaded. Build scripts take the size from one setting and fail a final that is not 1920x1080 (proposed in the show repo's edit asset audit, not yet built).
- 2026-12-02: recap asterisk and animations (Vincent, on the 261201 recap): the asterisk colour is set per format, red on Shorts and white on recaps and other 16:9 edited videos (the shared template entry below had made both red). Recap animations play behind the matted speaker instead of over a blurred shot, and the first 30 to 60 seconds carry the most. Shorts keep the T1 blur.
- 2026-12-02: shared template (Vincent, on the 261201 Shorts and recap): one design template for Shorts and recaps, every value in the show repo's `editing/scripts/template.py`, imported by both pipelines. The pixel break is the only transition, at the opening and at chapter changes; raw hard cuts within an idea or speaker; the red slash is retired. Music is a flat -40 dB bed from 0 s, 0.4 s fade in, no ducking, per-piece start point (was about 28 dB under the voices, ducked). T1 cutaways blur the live shot (sigma 28), hard on and off, no dark layer. Slow push-in on long single-speaker runs in recaps (0.0035 a second, capped at 1.10), the one exception to no zoom on people. The 16:9 edited-video asterisk is the red master top right, 96 px at 1120 / 64 on 1280x720 (was white on dark, black on light). The Shorts asterisk stays top right at x820 / y460 in the full-bleed layout too, which reverses the top-left placement of the layout entry below. No title cards, no sweeps.
- 2026-12-02: pixel opening (Vincent, on the 261201 Shorts): recaps and Shorts open on the background plate with the red asterisk and no text, then the existing pixel break (`pixel.py open`, wall style, 0.2 s hold, 0.5 s reveal) reveals the first shot. No title cards, no sweep transitions. Added as the second exception to hard cuts only. Pixel breaks between chapters were not decided here; the shared template entry above makes the break the chapter transition and retires the red slash.
- 2026-12-02: Shorts layout (Vincent, on the 261201 Shorts): the active speaker fills the full 1080x1920 frame with no bands, hard cuts between speakers, captions on the video and the b-roll animation below the captions. Replaces the stacked two-host layout (12 Nov). The red asterisk sits top left (centre x108 / y460) in this layout (reversed the same day: top right at x820 / y460, see the shared template entry). Built by `editing/scripts/shorts/solo.py` in the show repo.
- 2026-11-19: require shot-specific motion on a transparent canvas for graphics that sit over footage.
- 2026-11-19: require a named human's final-export sign-off, record first-cut and approved-final times, and verify an FFmpeg rebuild before delivery.
- 2026-11-13: merged `docs/show-prep/edit-style.md` and the earlier version of this page with the 11 to 13 Nov decisions: hosts first, Claude-built integrated motion, music bed, split edits, the stacked two-host Shorts layout, the goodbye and outro template, the standard transition, chapter gates, red asterisk on all Shorts covers, length by story.
- 2026-11-13: known gaps updated: a chapter-by-chapter runner now exists for plain cuts.
- 2026-11-14: no rule changed. Known gaps extended from the editing automation audit (Shorts builder, take-picking, title check, tweet and X copy, Related video, true peak mismatch, stale placement and skill references) and a "Proposed, not decided" section added that points to the audit.
- 2026-11-14: owner decisions locked. Shorts length is 45 to 90 seconds (was under 60). Shorts true peak is -1.5 dBTP (was -1). Tweet standard added: take first, one real receipt, burned-caption video attached, link in the first reply, three checks. Tweet and X copy added to the deliverables. The thumbnails row now points to the host-and-topic layout in applications (owner, 11 to 13 Nov). The 16:9 safe zone and no persistent corner watermark on screen shares are confirmed in placement. The radical-take prep steps are rules in show preparation.
- 2026-11-14: three owner rules from 13 and 14 Nov recorded. Titles are in Title Case (13 Nov). The X copy is full quality and is not shrunk to fit a smaller upload size (13 Nov). The thumbnail masters folder keeps only validated thumbnails (14 Nov, in applications).
- 2026-11-14: no rule changed. Known gap on the stacked Shorts builder updated: `stacked.py` exists in the show repo and is removed from the proposed automation list.
- 2026-11-14: colour rule added (owner, 14 Nov): every recording is measured and colour-corrected automatically from its own footage before the recap and the Shorts are cut, with no fixed look. The step is `editing/scripts/grade/` in the show repo.
- 2026-11-15: Shorts safe zones. Captions move out of YouTube's Shorts UI zone: at most 3 words a chunk (was 2 to 4), at most 780 px wide and centred on x468 inside x48-888 / y288-1248; full-frame captions at y1056 (was y1480), stacked captions stay on the seam. The Short video asterisk moves to centre x820 / y460 (was x940 / y290). New graphics safe box x48-888 / y400-1248 for asterisk, b-roll, mascots and pops. From the next episode (week of 22 Nov) animations are made natively per format (9:16 inside the box for Shorts, 16:9 for the long video), never a shrunken 16:9 clip in a Short; the published 261111 Shorts are not rebuilt. Tokens in `brand/tokens.json`, values read by the show repo's Shorts scripts and package check.
- 2026-11-14: no rule changed. Audio section notes a new default: the voice is levelled from its own measured loudness, compressed and de-essed automatically before the master. It is not an owner decision yet; the values were set by meter and wait on the owner's ear.
- 2026-11-14: no rule changed. Known gaps updated: a transcript take-picker now exists in the show repo (`editing/scripts/takes/`). It ranks candidates by the `clips` rubric; the 45 to 90 second length rule and the owner's pick are unchanged.
- 2026-11-14: no rule changed. Known gaps updated: a revisions log and a b-roll credits file now exist in the show repo (`editing/scripts/revisions/`) and are removed from the proposed automation list. Nothing is credited until a clip has a creator and licence recorded.
- 2026-11-14: no rule changed. Known gaps updated: the chapter runner now has an optional per-chapter motion layer (b-roll, mascot, layouts, keyword pops) in the show repo (`editing/scripts/chapters/`). It enforces the hard cuts, no-zoom, safe-zone and 80 percent hosts rules by validation; the animation has not been watched.
- 2026-11-14: no rule changed. Known gaps updated: a package check (`editing/scripts/package/`) and a dual render (`editing/scripts/render/`) now exist in the show repo. The title length and Title Case check and the X copy build are no longer open; the X copy caption style and the landscape caption zone are house defaults awaiting the owner. The link-in-the-first-reply rule is enforced as written.
