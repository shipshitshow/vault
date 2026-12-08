---
name: ops-reference
description: Small operational facts the rule pages lack (Studio tools, plans, offline claims)
---

Credentials, S3 and CDN profiles, YouTube scripts and limits are in [machines and access](../production/machines-and-access.md) and [agent rules](../production/agent-rules.md). Only what they lack (audited 8 Dec 2026):

- The Studio had `whisper-cli` with `ggml-small.en` (as of Nov; verify).
- Vincent has premium plans everywhere (X, YouTube and others). Do not design around free-tier limits.
- YouTube advice: do not unlist or delete low-view videos.
- "Studio offline" claims: the Remote Control session can drop while the Studio is up. Vincent says check again; do not tell him it is offline.
