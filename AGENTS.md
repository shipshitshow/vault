# Agents: start here

This repo is the source of truth for the Ship Sh*t Show: the brand kit, every editing and publishing rule, the working rules from the owner (Vincent) and the public archive. Read it before you act. Do not rely on an assistant's account memory: if memory and the vault disagree, the vault wins, and if a rule is missing, ask Vincent and add it here in a PR.

Main channel: https://www.youtube.com/@ShipShitShow. Clips: https://www.youtube.com/@ShipShitShowClips. Main app repo: https://github.com/shipshitshow/show.shipshit.dev.

## Read in this order

1. [Working rules for agents](production/agent-rules.md): scope, Git and PRs, how to work with Vincent, threads and `/roundup`, models.
2. [Machines, files and account access](production/machines-and-access.md): the Mac Studio, the `~/content` tree, S3 masters, keys, YouTube, Genfeed, LinkedIn and X routes.
3. [Editing, captions and broadcast](brand/editing.md): the one rulebook for edited episodes, Shorts, the shared design template, audio, gates.
4. [Publishing copy and release package](production/publishing.md): titles, Reel captions, description, tweet, schedule.
5. [Brand kit](brand/README.md) and [applications](brand/applications.md): identity, colors, asterisk placement, thumbnails and covers.
6. [Production handbook](production/index.md): show preparation, packaging, editing handoff, transcript archive.
7. [Agent memory](memory/README.md): Vincent's lessons and gotchas that are not rules. The rules above win over any note.
8. Show repo: `CLAUDE.md` and `docs/show-prep/` hold build values, script names and the app. They point back here for the rules.

## The rules you will hit first

- Scope: the shipshitshow channels and repos only. Nothing from Vincent's other products.
- Nothing public or scheduled (YouTube, X, LinkedIn, Instagram) without Vincent's OK on a decision card. Upload private first.
- Never create YouTube broadcasts or schedules. Vincent schedules streams himself in Restream.
- Questions to Vincent: one short decision card, asked once, never in prose. Short replies, lead with what is needed.
- Do the work yourself. Hand Vincent only what needs his hands, with the exact command or link. Never ask him for keys or to redo setup.
- Verify facts against docs, code and channel data. Name the source. Say plainly when unverified.
- PRs: branch from `master`, no `Co-Authored-By` trailer, squash-merge yourself once CI is green, never ask for review.
- Run tests and heavy work on the Mac Studio, never the MacBook. Media lives only in `~/content` on the Studio, one copy, never in a repo.
- Never load rendered images into your context. Share renders as playable 720p copies. Final exports are always 1080p.
- Validate one piece first, then the batch. Show test clips before full renders. Do not redesign approved elements.
- This repo is public: no secrets, tokens, account ids, environment ids or private host photos. Where a value is account-specific, write "ask Vincent".

## Changing a rule

Only when Vincent asks. Edit the one line, date it, add a change-log row on the page, open a PR and merge it when CI is green. CI runs `_admin/scripts/validate_archive.py` and `_admin/scripts/validate_brand.py`.
