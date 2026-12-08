---
name: thumbnail-files-and-lab
description: Thumbnail file handling lessons, review flow and Lab feedback habits
---

Where masters live is in [machines and access](../production/machines-and-access.md) (S3 masters, Library > Assets CDN) and [applications](../brand/applications.md) (masters, stamping). Audited 8 Dec 2026; re-verify states before relying on them.

## Files and review

- **List the whole bucket recursively before claiming gaps** (25 Nov). A one-prefix count wrongly said 21 of 78 masters existed and angered Vincent. At that date 77 of 78 main masters were on S3; `VoL0S9YUoqU` never aired, so nothing was missing.
- **Review flow (7 Nov, check the folder before assuming).** Vincent rejects a candidate by moving it to the Trash from `~/Desktop/thumbnails/_review` on his Mac. Never restore trashed files. Validated picks sit in `_review/validated/` as `<videoId>.jpg` (at most 2 MB) so he can drag them into YouTube Studio.
- **File names lead with the video id, then a space** (a double-click selects the id): `<id> <label>.jpg`.
- No thread makes its own Desktop thumbnail folder. He hand-uploads many thumbnails himself, so re-check the live thumbnail before any push.
- Stamp the asterisk at export with `bun run thumbnail:stamp`. The master is the clean render without it.

## Thumbnail Lab

- **Feedback (7 Nov).** Vincent asked "where is the new version of it?" for `bNAQtKp1pAo`, `AeTj2uU8J9U` and `EC59_bed_yM`: he had left revise notes or rejects in the local Lab and no thread acted on them. He gives feedback in the Lab as well as in chat and hates repeating himself. Before any thumbnail round or "what's left" answer, dump all Lab feedback (local and production) since the last check and handle every open note.
- **Local Lab login (6 Nov).** The Lab has since moved to Library > Thumbnails, so check the helper still exists first. The local `:3001` dev server kept showing "Producers only" when started from worktrees without the Clerk test keys: Clerk ran keyless and the allowlist never matched. The Studio primary checkout's `apps/app/.env.local` (git-ignored) is the single source of truth: edit in place with a backup, never overwrite. Start the Lab with the `~/bin/lab-dev [worktree]` helper on the Studio (ask Vincent for the host), never a plain `bun run dev` from a fresh worktree. It refuses to start when the Clerk keys, allowlist or `THUMBNAIL_LAB_DIR` are missing.
