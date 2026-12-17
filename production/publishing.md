# Publishing copy and release package

How titles, captions, descriptions, posts and the release package are written and sent out. The edit rules are in [brand/editing.md](../brand/editing.md); the working rules and approval gates are in [agent-rules.md](agent-rules.md). Nothing public or scheduled without Vincent's OK on a card.

## Titles

- Long video and livestream: about 45 characters at most, radical, Title Case (every word capitalised), no "[LIVE]" (13 Nov, 16 Nov).
- YouTube Short titles follow the same rule as Reels: 3 to 5 words, radical, Title Case (3 Dec, 4 Dec). The YouTube 100 character limit is only the hard ceiling.
- Voice (25 Nov): write the title as the take in a host's own words, blunt and short, often first person, a named product or group as the subject, an "!" is fine. Offer it straight, not three softer options, and fix only typos in a title Vincent wrote. Never use editorial framings ("Your New Job:"). Keep a product name even when the title runs long.
- Never overwrite a title or any metadata Vincent edited on YouTube: run `youtube:sync` and read the "since the last snapshot" diff first.
- YouTube tags are limited to 500 characters and a tag with a space counts as if quoted: build the list to about 480.
- Instagram Reel title: 3 to 5 words, not a full sentence, built on a radical fact, followed by the 3 hashtags. Vincent called two-paragraph Reel captions "way too long" on 3 Dec. Approved as the model: "My Mac Mini Tests Nightly", "AI Can't Fix Bad Taste", "Middle Management Is Next", "Full Automation Equals Average", "Faster Means Invoice Less", "One Person Replaces Five Managers", "SEO: Four People Became One", "AI Makes Employees Lazier".
- Vincent validates the list of Short titles before anything is published.
- Before a title, number or claim is used, check it against the episode transcript. Phrase a guest's claim as the guest's, never as fact. Do not credit a line to the wrong speaker.

## Copy checks

- Have Reel, Short and article copy reviewed through the Antigravity CLI before it goes to Vincent, when it is installed and set up on the Studio. Say plainly if it is not (3 Dec).
- Articles and posts (3 Dec): assertive, attributed statements ("Jorge's company went from 32 people to 1 with AI"). Never "we haven't verified" disclaimers, hedging or subjunctive phrasing in published copy. A claim that cannot be attributed is cut, not hedged. Structure as sections that give readers usable lessons or leverage. The full rule is in [brand/editing.md](../brand/editing.md#article-and-post-copy).
- Write X copy as a sharp take with a punchy first line, not a description of the video (13 Nov). The tweet standard is in [brand/editing.md](../brand/editing.md#tweet-and-x-copy).

## Description

The YouTube description and the LinkedIn post are the same text (3 Dec decision):

1. A hook line with the stakes.
2. One question.
3. "We're discussing..." followed by the topics.
4. "Bring your questions to the chat."
5. Three hashtags.

Chapters come from the final timeline, never the full-stream clock. Link the full episode in each Short's description once the episode is live.

## Release package per episode

Final video, title, three thumbnails, the Shorts, an X copy with captions burned in (X Premium, no size cap, full quality) and a drafted tweet. Follow the [native recap checklist](../brand/editing.md#tweet-and-x-copy). Vincent schedules the tweet himself on @shipshitdev. Once he confirms, mark it scheduled and skip Genfeed. The long YouTube video has no burned-in captions (YouTube gets an SRT track), so the X copy is its own render in the episode folder (13 Nov). The long video goes at 5 pm, with the Shorts spread around it (3 Dec). Put the YouTube link in the first reply to the tweet.

## Short scheduling

Spread the Shorts across the day, for example the first at 4 pm CET and then one every 4 hours. Follow what Vincent says for each episode (2 Dec). All Shorts go to the main channel. Each sets the full episode as its Related video once the episode is public ([machines and access](machines-and-access.md#youtube)). Shorts also go out as Instagram Reels.

## Channels

Where each channel is published from, and which account, is in [machines and access](machines-and-access.md#social-accounts-and-routes). In short: YouTube through the repo scripts; Instagram, the LinkedIn post or article and ordinary X posts through Genfeed. Recap video tweets go directly through X. The video never goes to Genfeed.

## Topic performance

Business and operator use and head-to-head comparisons perform best; pure model news lags (hypothesis from view counts, no CTR or retention, see [applications](../brand/applications.md#thumbnails-and-social)). The show is not a model-testing or benchmark show (3 Oct).

## Recurring names

- "Future Brian" is the name to use for the editor behind the 261111 "Is Video Editing Dead?" viral post: X @ForwardEditor, YouTube @ForwardFutureBrian (handle not re-verified). He accepted Vincent's invite and is the show's first guest (16 Nov). Keep claims about him attributed to his own posts and tag him only after he agrees.

## Change log

- 2026-12-17 — Distinguished native X recap uploads from ordinary Genfeed posts.
- 2026-12-04: Short titles are 3 to 5 words like Reels; title voice, tag limit and the no-overwrite rule added from project memory; LinkedIn goes through Genfeed as a post or article, never the video (Vincent).
- 2026-12-03: first version, exported from project memory (Vincent, via the coordinator).
