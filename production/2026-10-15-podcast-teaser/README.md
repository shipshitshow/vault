# Ship Sh!t Show podcast teaser

Created 15 October 2026 from the latest completed episode visible on the channel:
[Muse Wonder: Better Than Fable 5.1 or Opus 5.5?](https://www.youtube.com/watch?v=M1EEEl4M6-4).

## Finished files

- `podcast-teaser-vertical.mp4`: 1080 × 1920, 30 fps, 18 seconds, H.264/AAC.
- `podcast-teaser-landscape.mp4`: 1920 × 1080, 30 fps, 18 seconds, H.264/AAC.
- `thumbnail-a-one-prompt.jpg`: recommended first candidate.
- `thumbnail-b-worth-it.jpg`: value/tradeoff candidate.
- `thumbnail-c-we-tried-muse.jpg`: firsthand-experience candidate.
- All three JPEG thumbnails are 1920 × 1080 and below 650 KB. PNG masters are included.
- `video-reference.png`: the identity-preserving edit prepared for reference-video generation.
- `sources/brave-podcast-screenshot.jpg`: the actual screenshot captured in Brave.
- `sources/podcast-frame-01m11s.png`: clean original frame extracted from the podcast.
- `generation-prompts.json`: complete prompts used with built-in image_gen, including the headline spelling correction.
- `edit/render_teaser.py`: reproducible typography, crop, audio, and video assembly.
- `podcast-teaser-*-filmstrip.jpg`: exported picture checks.

## What the teaser says

The actual exchange at approximately 10:29–10:44 is the hook: Vincent describes one codebase audit, Mitchell jokes about the money, and Vincent describes roughly half the five-hour allowance and 30% of the weekly allowance. This is his firsthand account, not a universal performance or price claim. The teaser keeps the distinction between those two limits. No invented dialogue or cloned voice is used.

The original source excerpt begins at 10:27. The edit begins 1.5 seconds into that excerpt. The closing two-and-a-half seconds use the AI-edited battery-microphone still as an illustrative quota metaphor. Its faces are not animated by a generative-video model. Real source footage is cropped into a two-host layout, and its original audio is normalized with a -1.5 dB peak ceiling.

## Three thumbnail hypotheses

Hold the episode's existing title fixed if testing these thumbnails alone. No test has been run and no winner is claimed.

| Candidate | Hypothesis and intended inference | Composition and crop | Exact copy |
|---|---|---|---|
| A — first/default | The concrete usage-limit story gives viewers a reason to hear the experience. One prompt can have a noticeable quota cost in this particular account. | Large real hosts above a black poster band; microphone capsule becomes an illustrative half-full red energy cell. | `MUSE WONDER`; `ONE PROMPT.`; `HALF THE LIMIT.` |
| B | A direct value question makes the hosts' uncertainty interesting. Viewers infer a candid discussion of whether to spend their own time and quota trying Muse. | Vincent close-up at left, Mitchell in an inset, large question typography and restrained red paint. | `WORTH IT?`; `MUSE WONDER` |
| C | Firsthand experience attracts viewers who want operator reports. Viewers infer that these hosts actually tried the model. | Vincent large at right, Mitchell in a smaller photograph, ivory poster field at left. | `WE TRIED`; `MUSE.`; `SHIP SH!T SHOW` |

All three use the real 01:11 frame as their identity reference, the channel's red/black/warm-ivory palette, photographic faces and restrained grain. Exclusions: invented shock expressions, third-party endorsements, fake product screenshots, unsupported benchmarks, fabricated bills, extra people and episode numbers. The full generation prompts are saved in `generation-prompts.json`.

Small-size review: large headlines remain the primary read, both hosts remain identifiable, eyes and mouths are unobstructed, and the text sits inside the canvas. The tiny Muse label is secondary. A is the first candidate because its visual metaphor matches the actual excerpt; B and C test distinct questions about why a new viewer should care.

## Reference-video generation status

The [supplied tutorial](https://www.youtube.com/watch?v=naFffZo06VY) was read in full. Its method is a real clip plus an edited frame that retains the complete scene, with a localized object replacement and preserved facial structure.

Both the original five-second host reference and the edited full-scene frame are saved. The Genfeed connector returned no brands, and both attempted upload reservations failed with `Select a valid brand in this organization before requesting a media upload.` No assets were uploaded and no Genfeed video generation was submitted. The model-specific estimate returned for Seedance 2.5, five seconds, 1080p, 16:9 was 385 credits. This estimate is not spending approval.

Prepared motion instruction, for use only after brand access and paid-generation approval are resolved:

> Use the original five-second podcast video as the motion and identity reference, and the edited full-scene frame as the sole appearance-change reference. Preserve both real hosts' exact facial structure, expressions, speech motion, clothing, framing, split screen, rooms, and camera stability. Replace only the silver capsule of Vincent's microphone with the half-full translucent red energy cell shown in the edited frame. Let its red glow pulse gently; track it accurately with the microphone. Keep hands, headphones, earbuds, stand, and all background details stable. Do not add speech, music, text, camera moves, additional objects, exaggerated reactions, face smoothing, or new cuts. Five seconds, 1080p, 16:9. Retain or mute original source audio; do not generate dialogue.

## Checks and limits

- Inspected five exported timestamps in each aspect ratio, including the final still; no unexplained black picture or obscured faces.
- Confirmed encoded resolution, frame rate, audio stream and duration with ffprobe.
- Measured final audio peak at -1.5 dB; no clipping observed in that measurement.
- Captions use the retrieved transcript and its coarse timestamps. YouTube's word-timed subtitle download returned HTTP 429, so frame-accurate word timing was unavailable.
- Source transcripts, short media excerpts, prompts and rendering source are retained locally. Nothing was published to YouTube or social accounts.
