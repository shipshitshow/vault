# Artwork and web applications

Read [identity](identity.md), [tokens](tokens.json) and [inventory](inventory.json). Keep current recipes distinct from historical briefs.

## Channel artwork

**Main avatar:** red six-arm asterisk on charcoal. **Clips avatar:** white asterisk on charcoal. A square source must survive the destination’s actual circular crop. No faces, lettering or border around the standalone avatar mark.

**Banner:** approved hosts, Vincent left and Mitchell right, natural color on charcoal. Baseline is **Think AI**, optionally preceded by the standalone asterisk. No colon or oversized central logo block. Keep both full shoulders in the master and verify the actual desktop/mobile/TV crops.

**Personal PFPs:** matching three-quarter framing, natural color, charcoal background and consistent lighting/camera height. No asterisk on the person or backdrop. Preserve identity and natural proportions.

**Podcast cover:** full name, approved host imagery and a simple readable hierarchy. Check the small destination crop. Do not imply an unapproved sponsor relationship.

## Thumbnails and social

Use the actual episode or final edit for claims. The video title and art must promise the same truthful answer. **Hosts at the edges, topic in the middle, no title text** (owner decisions, 11 to 13 November 2026; this replaces the 26 October 2026 "topic first, no host faces" rule).

- **Hosts.** Both hosts appear as large, tight face close-ups at the far left and right edges, at the same size, turned about three-quarters toward the centre (12 Nov). In the approved 13 Nov finals one host looks toward the centred subject and the other looks at the viewer. Expressive and excited, but not wide open or laughing. No microphones, no headsets.
- **Topic.** The topic person or subject sits centred between and behind the hosts, big, in studio-portrait or high-contrast greyscale. The background illustrates the topic of the video in colour, kept simple, and fills the frame to the top edge with no empty band.
- **Edited video and livestream differ.** The two thumbnails of one episode never share the same composition: same layout, different middle scene. The livestream version keeps red rim lights on the hosts. Never recolour the whole frame red.
- **Generation.** Generate the whole frame in one pass with the image generation CLI. Every revision is one fresh full generation with the Codex CLI image generation (13 Nov): never edit an edit or chain passes, always start from the cleanest one-pass render and downscale once. Generate every concept and show the renders. Never paste or composite a face patch onto a finished image. Host likeness comes from the approved host references: for every thumbnail, the rested 3x3 character sheets `vincent-character-sheet-3x3.png` and `mitchell-character-sheet-3x3.png`, kept outside git (owner, 1 December 2026).
- **Real things only.** Real logos, real profile pictures and the show's own assets. They live on the app CDN, browsable in the producer app's Library > Assets: check there first for every person and logo and say plainly when one is missing ([machines and access](../production/machines-and-access.md#thumbnail-masters-on-s3), 13 Nov). Do not invent vendor logos or replace requested generated artwork with static SVG portraits.
- **Likeness.** Never use frames of a public video for a host's likeness. If the 3x3 sheet cannot be found on the machine, stop and say where it is expected (`_assets/sources/hosts/` in the Studio's brand folder) instead of substituting. Score likeness against the sheet and held-out real frames, never only against the reference that was fed to the model (13 Nov).
- **Framing and expression.** Both hosts at the same head size and the same eye level, no empty dark band above the heads, people fill the width edge to edge. Expressive and excited, never with a wide-open mouth and never a coy tilted smirk (owner, 3 Dec, confirmed on a card). Edited video: hosts turned three-quarters, leaning monochrome. Livestream: hosts facing the lens, leaning red. The palette follows the topic. The topic person is a famous or recognisable figure whose likeness is the owner's call per video.
- **Guest streams (owner, 17 Nov, confirmed 4 Dec).** Both hosts on the left and the guest on the right, all turned three-quarters toward each other (turned, not frame height), faces big and tight, eye lines level, expressive smiles, one continuous uncut background with a bottom margin. No title card or title text. The guest's own front-facing photos and their OK come before any likeness is used.
- **Who stands for what (6 Nov).** CEOs embody their company: Altman is OpenAI, Dario is Anthropic, Elon is xAI, Zuckerberg is Meta, Peter Steinberger is OpenClaw (black cap with an orange lobster, glasses, short beard, on every OpenClaw thumbnail). The video's subject company's CEO is the hero, one main character per thumbnail. Poteto videos are kawaii anime, matching her profile picture, as the only exception to photoreal. Logos are official files, small, never drawn, and not mandatory when the person is recognisable.
- **Inputs and speed (30 Nov, 24 Nov).** Face-sized crops of each person go to the generation call as real image inputs; verify the call payload, not the agent's report, and run a face-match check before showing. A thumbnail round lands in minutes: 2 to 3 draws per variant, ship the best with its flaws named, re-roll only on request. Every draft is attached inline in the thread.
- **Truth order and masters (7 Nov).** The YouTube channel is the reference, then the production Lab, then localhost. The master is the clean one-pass render without the asterisk; stamp it at export with `bun run thumbnail:stamp`.
- **What performed (Reporting API, 11 Oct to 22 Nov, small sample).** Long-form CTR 1.6% overall, edited cuts 2.6%, livestreams 1.0%. A concrete subject, a real person at work or reacting, beat CEO or logo news (Grok 4.6 live 7.5%; a sweating Altman 0.7%, a Zuckerberg and logo card 0.6%). A hypothesis, not a proven rule; start new briefs from a concrete scene with a story.
- **Order and ownership.** Thumbnails are generated last, after the video and Shorts are finished and the owner has validated the direction. One thumbnail thread owns art direction and the template; edit threads hand it their feedback instead of working on art themselves (12 Nov).
- **Shorts cover moods.** Afraid for danger, a hack or bad news; attentive when an authority talks; supportive when someone is treated unfairly; a confident grin for wins. Never depict anyone being hurt (12 to 13 Nov).
- **Existing thumbnails.** Published thumbnails are not mass-updated to this layout (13 Nov).
- **Masters.** The thumbnail masters folder keeps only thumbnails the owner has validated. Tests and rejected versions do not go there (owner, 14 Nov 2026).

Prefer operator/business-use and head-to-head framings; pure model-news framing is the weakest. That ranking comes from view counts of the channel inventory, without CTR or retention, so treat it as a hypothesis.

The exact six-arm thumbnail signature is always **top-right**, inside the format-specific safe margins. At 1280×720 its viewport is x1120/y64, 96×96, with equal 64px top/right insets. For a 1080×1920 Short cover use the red master at x880/y345, 120×120 (centre x940/y405): 345px top and 80px right. It is the same red master as the Short video, placed lower (the Short video mark sits elsewhere, in the graphics safe box, see [placement](placement.md)) because the Shorts grid and other surfaces crop the top of the cover. Scale all coordinates uniformly with the canvas. Use the [thumbnail safe-zone contract](thumbnail-safe-zones.md), including crop and UI checks. White on dark (black on light) identifies edited videos; red identifies livestreams. No box, additional dot or waves. On website thumbnail presentations use the same proportional top-right placement. Existing approved default OG artwork retains its separately documented layout. If an image already contains the signature, do not add a duplicate.

Use the supplied red/white SVG master as an editable production layer. A subtle material finish, scene-matched edge light or restrained texture may connect the mark to the artwork; preserve its exact upright silhouette, proportions, base color, safe margins and small-size contrast. Keep it subordinate to the subject. Reserve its space while generating the scene, then composite the actual master; verify a generated preview against that master before final export.

Long-form thumbnails carry no title text (owner, 11 November 2026); the faces and the topic take the space. Keep exact production logos and signatures editable. Inspect the export at feed size for likeness, cropping, contrast and official logo accuracy. Three requested thumbnail variations are hypotheses, not proven winners.

**Website OG cards:** 1200×630 exports. The approved business card is monochrome “Your idea. We ship it.” The selected show card is host-led “Think AI” with the red bottom-right asterisk and **no top-left show wordmark**. Use stable versioned image URLs in both Open Graph and Twitter metadata. Preserve author/episode-specific metadata where provided.

**Shorts:** real selected footage, short editable captions and destination-safe placement. Keep brand art distinct from factual source footage. Check the actual platform UI and crop. Short covers are a host close-up looking at the viewer plus the topic person, with an expression that matches the topic's mood, and the red asterisk (owner, 12 to 13 November 2026); the full rule is in [editing](editing.md).

## Web and partners

Both sites start in dark mode. The show uses red primary actions; the commercial identity is monochrome. They share typography, the asterisk and photographic treatment while keeping distinct wordmarks and purpose. Public, auth, producer, secondary pages, favicons and topic/social cards consume the same applicable tokens. Do not fix one homepage while leaving a parallel local palette elsewhere.

Use semantic web tokens for brand color, text, surfaces, borders and action contrast. Prefer existing shared components. A status/category/vendor color is not automatically a brand violation. Photos use their native aspect ratio with integrated edges, full heads/shoulders and a stacked mobile composition.

An app’s **`/shipshitshow` page** introduces its actual connection to the show while retaining its own header. Use a truthful introduction, watch action and useful app-specific resource/action. Do not invent an offer or call an owned app a paid sponsor. Company names and URLs do not replace approved official logo files. Vincent coordinates external site updates; this guide authorizes no outreach or account changes.
