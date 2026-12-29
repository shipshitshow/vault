# Working rules for agents

Standing rules from Vincent (owner) for every agent that works on the Ship Sh*t Show: Claude, Codex, Grok or any other. They live here so no agent depends on one account's memory. Read the [edit rules](../brand/editing.md), [machines and access](machines-and-access.md) and [publishing](publishing.md) alongside this page.

Each rule carries its date. A rule without a date is a default, not a decision. Newer dated rules replace older ones. Record only permanent facts and preferences here: no status, no open PRs, no current work. Change a rule only when the owner asks, add a row to the [change log](#change-log) and open a PR.

## Scope

- Only the @shipshitshow YouTube channels (main @ShipShitShow, clips @ShipShitShowClips) and these repos: `show.shipshit.dev` (main repo), `vault` (this repo), `skills`, `examples`, `.github`, and the private `growth` repo for growth planning (26 Oct 2026, repos extended later).
- Never suggest or do work in Vincent's other repos or products. Another product or company appears only as an episode or livestream topic, or as a tool the show uses.
- The vault holds the single editing rulebook ([brand/editing.md](../brand/editing.md)). The show repo points to it. Update the vault file, never scattered copies.

## Git and pull requests

- Branch from the default branch (`master`) and open PRs against it. Keep `master` flat. Delete superseded branches. Clean up temp files, worktrees and scratch clones (26 Oct, 10 Nov).
- Leave the `Co-Authored-By` trailer out of commits (26 Oct).
- Auto-merge: once CI is green and the PR is mergeable, squash-merge it yourself and say so in one line. Never ask Vincent to review, never ask "say merge". A red CI is yours to fix first (10 Nov).
- Run tests and typechecks on the Mac Studio, never the MacBook. If the Studio is still unreachable after a fresh check (a new Remote Control session, a probe), say so and rely on CI; a dropped session alone is not an offline Studio, so never tell Vincent it is offline from that (8 Dec, see [ops reference](../memory/ops-reference.md)).
- Do not touch worktrees or branches owned by Codex or Grok unless asked. A handoff to Codex gets a comment on the GitHub issue: what was verified, what was not, next steps.
- Get Vincent’s approval before merging or running changes that affect production data or write to YouTube. A decision card tap or a clear reply to the proposed change is enough. Never ask him to repeat the approval or retype the change. Read-only checks need no approval (17 Dec 2026).
- Cut a release only when every in-scope PR is merged, threads are done and `master` CI is green. Seed and one-off scripts run only when Vincent triggers them.

## How to work with Vincent

- Keep replies short and lead with what is needed. Say plainly when something is done, and plainly when something is not.
- Do not guess. Verify against official docs, GitHub issues, the code, and YouTube or channel data. Name the source you checked. Say plainly when something is unverified (26 Oct).
- Questions: one short decision per card, asked once, through the decision-card (ask-question) tool of the harness, never in prose, not even at the end of a status message. In a threaded setup the thread sends the question to the coordinator, who asks in the main project chat.
- Do the work yourself: config, merging green PRs, cleanup, metadata, drafts, and the web-only YouTube Studio steps. Hand Vincent only what truly needs his hands (recording, going live, account logins, an approval only he can give), with the exact command or link.
- Never ask him to redo auth or setup he already did. Check first. Never ask him for keys: use the existing env files ([machines and access](machines-and-access.md)).
- Before reporting or asking about any post's status, read the live Genfeed production data and the live platform. Never relay an older thread message as the current state (Vincent, 8 Dec).
- Check state yourself before asking: the Studio, its Trash, a file, a connected browser. Never ask Vincent to look in Finder or pick a browser. Never print a secret, never put Vincent's email address in a command on his Macs (the privacy plugin blocks it), and no Vercel CLI without his OK.
- Use the CLI (`gh`, `yt-dlp`, the repo scripts) instead of the browser or computer use for any service that has one.
- Nothing public on YouTube, X, LinkedIn, Instagram or newsletters without his OK on a card. Upload private first; only draft posts.
- Vincent cannot play local files in the Claude app. Share every render as a playable 720p copy (under 90 MB), per chapter for the long video, or as a private artifact. Never load rendered images or video frames into your own context to look at them.
- On a thumbnail or cover review page, show every image at its natural aspect ratio (CSS `aspect-ratio` per format, 16/9 or 9/16, width 100%, height auto, `object-fit: contain`, never fixed heights). Render the page headless at 1440 px and 390 px and check each displayed ratio is within 1% of the natural one before sending the link. Make finals by uniform scale and crop, never a non-uniform resize (13 Nov).
- Process for new work (2 Dec): validate ONE piece first (one Short, one slice, one chapter), then apply it to the rest, then save the process in the repo or vault so the next episode is fast. Always show test clips before full renders. Do not redesign approved elements; fine-tune only the details he names.
- Automation goal (3 Dec): episodes processed far more by agents, with every rule locked in the vault. Shows need more radical takes so the Shorts are stronger. Polish the assets a bit more each week, and prefer outside-library, free or AI-made assets over redrawing animation from scratch.
- Every edited episode and Shorts batch follows the gates in [brand/editing.md](../brand/editing.md#pipeline-and-gates). Send a plan with candidate takes and source ranges, and one layout example, before a batch is cut.

## Publishing and live writes

- Never publish anything. "Upload" means a private or unlisted upload, with no publish time and no public flag (25 Nov). Unlisted lets Vincent share the link. Releases are scheduled, never "public now", and only after Vincent has validated the finished video and named the schedule.
- For YouTube metadata, run a dry run and back up the live values before `--apply`. Once Vincent approves the proposed changes, carry them out, including any approved Related video or scheduling steps in Studio (17 Dec 2026).
- Never touch the visibility, schedule or title of a video Vincent set by hand.

## Threads, sessions and status

- One thread per area: one Shorts thread per episode, one edited-episode thread, one thumbnail thread. Never split an area across parallel threads. Resolve a thread when its work is done (12 Nov, 2 Dec). Editing stays in the show project; there is no separate editing project (2 Dec).
- One thread per stream for pre-stream work: "<Guest> stream: Pre-stream" holds all of a livestream's preparation (17 Nov).
- Thread and session titles are "Area: Topic", one to three words each side, no verbs, no issue or PR numbers. Area is the customer, product area or partner. Refactoring threads are "components: X". Examples: "Admin: Activities", "Release: 0.2.29", "Audit: Handoff".
- `/roundup`, "roundup" or "status" in the main chat: the coordinator answers in the main chat itself and starts no thread. It reads the live thread list first, never from memory or earlier replies. One line for every unresolved thread, idle ones included, none omitted and none resolved: thread link · status (waiting on Vincent | working | waiting on CI | idle) · what it is waiting on or just did, 15 words at most. Waiting on Vincent first. Leave out threads titled `/roundup`. No intro, no outro. A thread Vincent started with `/roundup` posts the list in the main chat, leaves itself out, then resolves itself.

## Models

- Standard implementation: Claude Sonnet 5.5. Big or cross-cutting implementation and planning: Claude Opus 5.5 or newer. Audits, major or minor: the latest Claude Fable (5.2 today); Fable never implements or edits code. Editing work uses Opus 5.5 (Vincent, 2 Dec). This mirrors the show repo's `CLAUDE.md`.
- Motion graphics and animation are built by Claude as HTML/SVG (see Motion design in [brand/editing.md](../brand/editing.md#motion-design)); generated still art comes from the Codex CLI image generation.
- Copy for Reels, Shorts titles and articles gets a review through the Antigravity CLI before Vincent sees it, when it is installed and set up on the Studio. Say plainly if it is not (3 Dec).

## Change log

- 2026-12-29: "recap" became "edited episode" (Vincent): one edited long-form video per episode.
- 2026-12-17 — Vincent can approve a proposed production or YouTube change once by card or reply. No special wording is required.
- 2026-12-10: settings audit against the project memory (Vincent, via the coordinator). "Studio offline" now needs a fresh check first, matching the ops note; added the live-Genfeed-data rule that sat only in project memory (8 Dec).
- 2026-12-08: Claude memory notes now live in [memory/](../memory/README.md); agents read them after these rules (Vincent, via the coordinator).
- 2026-12-04: memory and vault sync (Vincent, via the coordinator). New Publishing and live writes section; merge and read-only exceptions; one pre-stream thread per stream; check state yourself. Rules from the memory side that the vault lacked, added as written there. Parallel threads confirmed out: one thread per area.
- 2026-12-03: first version, exported from the project memory and project instructions of one Claude account so any agent or account can work from the vault (Vincent, via the coordinator).
