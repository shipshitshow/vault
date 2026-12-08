---
name: memory-index
description: Index of Claude working notes kept in the vault; read before starting work
---

# Agent memory

Working notes from earlier sessions: Vincent's lessons, gotchas and calibration examples that are not rules. They live here so any Claude account or other agent reads the same notes, and no separate memory repo is needed (Vincent, 8 Dec 2026).

**The vault wins.** Edit, publishing, access and brand rules are in [AGENTS.md](../AGENTS.md), [agent rules](../production/agent-rules.md), [machines and access](../production/machines-and-access.md), [editing](../brand/editing.md) and [publishing](../production/publishing.md). A note here never overrides them. If a note and a rule disagree, follow the rule and fix the note.

## How to keep notes

- One note per subject. Start it with front matter (`name`, one-line `description` under 80 characters). Keep it under 4 KB; split rather than grow.
- Before adding a note, check that no rule page already says it. A decision that changes how agents work goes into the rule page as a dated line, not here.
- Date every claim. Notes can be stale: re-verify paths, commands and states before relying on them.
- The repo is public: no secrets, tokens, account or environment ids, hostnames, email addresses or private host photos. Write "ask Vincent" where a value is account-specific.
- Do not keep status logs, open PRs or current work here.

## Notes

- [Working lessons](working-lessons.md): the team, repos and small habits the rule pages lack.
- [Operational facts](ops-reference.md): Studio tools, plans, how to treat "Studio offline".
- [Verify a video by ID](youtube-verify-by-id.md): a missing sync row is not a deleted video.
- [Title voice examples](titles-voice.md): picked and rejected titles; the rules are in publishing.
- [Thumbnail files and Lab](thumbnail-files-and-lab.md): file naming, review flow, S3 audit lesson, Lab feedback, local Lab server.
- [Producer app UI rules](app-ui-rules.md): filters, grids, episode pages, talking points.
- [App deploy and assets](app-deploy-and-assets.md): production-write gotchas and the Library > Assets push.
