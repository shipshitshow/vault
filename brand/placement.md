# Asterisk and frame placement — one table for every format

This is the single lookup for where the six-arm asterisk goes, how big it is, and how a Short video is laid out. It adds no new rule: the numbers come from [tokens.json](tokens.json) (`thumbnail.signature`, `thumbnail.landscape_1080`, `thumbnail.shorts`), and [thumbnail-safe-zones.md](thumbnail-safe-zones.md) explains why. If this page and the tokens ever disagree, the tokens win and `_admin/scripts/validate_brand.py` fails.

## The asset

| Use | File | Colour |
| --- | --- | --- |
| Edited video, on the picture (the edited episode and every other 16:9 edit, since 2 Dec 2026) | [assets/asterisk-white.svg](assets/asterisk-white.svg) | #FFFFFF, on every shot |
| Edited video and clip thumbnails | [assets/asterisk-white.svg](assets/asterisk-white.svg) | #FFFFFF on dark artwork |
| Thumbnail on light artwork (edited video and clips) | [assets/asterisk-black.svg](assets/asterisk-black.svg) | #0D0D0D |
| Livestream (thumbnail, scene, slate); Short video and Short cover | [assets/asterisk-red.svg](assets/asterisk-red.svg) | #E83B3B |

Same three masters everywhere (96×96 viewBox, hashes in [inventory.json](inventory.json)). Never redraw, recolour by eye, or use a font glyph. Scale the SVG uniformly; do not stretch, rotate or nudge it.

## Position and size (always top-right)

Size and clearances are measured on the **whole 96×96 viewport**, transparent padding included. The drawn star fills 88/96 of it.

| Format / canvas | Viewport | x / y | Top / right clearance | Width as % of frame |
| --- | --- | --- | --- | --- |
| 16:9 thumbnail, video review proxy, live scene, slate — 1280×720 (video finals are 1920×1080, see [editing](editing.md)) | 96 | 1120 / 64 | 64 / 64 | 7.5% |
| 16:9 — 1920×1080 | 144 | 1680 / 96 | 96 / 96 | 7.5% |
| 16:9 — 3840×2160 | 288 | 3360 / 192 | 192 / 192 | 7.5% |
| 9:16 Short cover — 1080×1920 | 120 | 880 / 345 (centre 940 / 405) | 345 / 80 | 11.1% |
| 9:16 Short video — 1080×1920 | 120 | 760 / 400 (centre 820 / 460) | 400 / 200 | 11.1% |
| 9:16 Short cover — 2160×3840 | 240 | 1760 / 690 | 690 / 160 | 11.1% |
| 9:16 Short video — 2160×3840 | 240 | 1520 / 800 (centre 1640 / 920) | 800 / 400 | 11.1% |

Clearances are 5% of frame width on the left/right edge in 16:9. In 9:16 the Short cover and the Short video use the same red master at 120 px (owner decision, 5 Nov 2026). Since 7 Nov 2026 the cover mark sits lower, at y345 (centre y405), because the Shorts grid and other surfaces crop the top of the cover and the mark at y230 was partly cut off; the Short video mark was moved separately on 15 Nov 2026 (see the Short video section below). The 1920×1080 row is exactly 1.5× the 1280×720 row; any other 16:9 size scales the same way.

Not covered by this table: the default 1200×630 website OG card keeps its separately documented red bottom-right asterisk. An image that already has the star baked in gets no second one.

## 9:16 Short video (locked by the owner, 5 Nov 2026; mark and caption zone revised 15 Nov 2026)

The edited Short itself has its own locked template, set by Vincent after the 261103 Shorts and recorded in the show repo's `docs/show-prep/edit-style.md`. Since 5 Nov 2026 the Short cover uses the same red mark, placed lower at y345 since 7 Nov 2026 (the 9:16 cover row above).

Note, 2 Dec 2026: the Frame row below is superseded by the full-bleed layout the owner asked for on 2 Dec (only the active speaker, full screen, captions on the video, the b-roll card below them), described in [editing](editing.md), which wins. It replaced the stacked two-host layout of 12 Nov. The Asterisk, Captions and Safe box rows were revised on 15 Nov 2026 (below).

| Element (1080×1920) | Locked value |
| --- | --- |
| Asterisk | [Red master](assets/asterisk-red.svg), unmodified, 120×120 viewport centred at x820 / y460 (x760, y400; clearance 400 top, 200 right), inside the graphics safe box. Since 15 Nov 2026 (was centred x940 / y290: under the header chips and clipped by the right edge on a phone). The same position in the full-bleed layout (confirmed 2 Dec 2026; the top-left placement tried earlier that day was reversed), see [editing](editing.md). Never moved or resized per Short |
| Frame | The speaker fills the whole 9:16 frame (static cam crop, no blur, tile or bars). No title text |
| Captions | White, bold uppercase, spoken word in #E83B3B, at most 3 words a chunk. Full-frame Shorts: centred at x468 and y1056 (about 55% down), at most 780 px wide. Full-bleed layout (2 Dec 2026): same x and width, at y1180 (y1320 with the low-face override, below y1248, see [editing](editing.md)). Stacked layout: same x and width, on the seam at y960. Inside x48-888 / y288-1248 (Google's universal ad safe zones reserve 48 left, 192 right, 288 top, 672 bottom). Since 15 Nov 2026 (was y1480, about 920 px wide) |
| Bottom clear | Nothing below y1248 (was y1570) |
| Graphics safe box | x48-888, y400-1248, for the asterisk, b-roll, mascots and pops: below the header and chips (to about y375 on a phone), left of the right rail (from about x917, y995) and above the title block (from about y1660). Captions keep the larger y288 top |
| Animation format | From the next episode (week of 22 Nov 2026) animations (b-roll, mascots, pops) are made natively for each format: a 9:16 version inside the graphics safe box for Shorts and a 16:9 version for the long video, never a shrunken 16:9 clip placed in a Short. The published 261111 Shorts are not rebuilt |

If the asterisk hides the subject, move the crop, not the mark.

## Edited-episode thumbnail

On a [green set thumbnail](applications.md#thumbnails-and-social) the white mark is top right, behind Mitchell (owner, 29 Dec 2026): his head and hair overlap it and stay in front. It is 150 px at x1120/y20 on 1280×720, larger and nearer the corner than the table's row, so it still reads with part of it covered. If the head sits differently, move the mark until at least four of its six arms show. The video itself keeps the table's size and position.

## 16:9 video

Edited video, livestream scenes and slates use the 16:9 rows. Captions and lower thirds stay left of and below the mark so it is never covered; verify against the actual camera and caption positions. Names are small, and edited video carries no topic label.

- **Colour follows the video the image belongs to, not the source it was cut from.** An edited episode or other edited video carries the white master top right; Shorts carry the red one (owner, 2 Dec 2026, shared template in [editing](editing.md)). Its thumbnail is white on dark (black on light), even when the footage came from a livestream. Only a thumbnail, scene or slate of an actual livestream is red. The one exception is Shorts: the Short video and its cover both use the red master.
- **Safe zone (owner, 14 Nov 2026).** Keep text, captions and readable UI inside the same 5% margin on every edge (96 px at 1920×1080) and clear of the mark's box (x1680 to 1824, y96 to 240 at 1920×1080) wherever the mark appears. Full-frame b-roll may fill the frame; its subject stays inside the margin. Scale uniformly for other sizes.
- **Screen shares: product UI wins.** There is no persistent corner watermark on edited video. The mark appears on thumbnails, slates and host scenes. If a scene template carries it over a screen share, use the same corner only when it covers no readable product text or UI; otherwise leave it out of that scene rather than moving it. (Owner, 14 Nov 2026.)

## Who must follow this

Thumbnail prompts and composites, the Thumbnail Lab, Shorts and clip edits, recap and overlay skills, Restream layouts, and any export that carries the mark. Record kit revision and the logo hash with each export (see [production.md](production.md)). A placement that differs from this table needs the owner's explicit approval, recorded with the export.
