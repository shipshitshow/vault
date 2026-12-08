---
name: youtube-verify-by-id
description: Before calling a video gone, read it by ID; a sync row can vanish (25 Nov)
---

25 Nov 2026: the Studio's `youtube:sync` list showed the public video `bNAQtKp1pAo` as gone, and the thread told Vincent so. He showed it was live. A direct lookup by ID showed it public with 59 views. The list comes from the channel's uploads playlist, which had dropped it on YouTube's side (cause unknown). The sync script and its paging were fine.

**Why it matters.** A wrong "your video disappeared" alarm costs Vincent trust and time.

**How to apply.** Before reporting any video as removed, missing or changed, read it by ID (`videos.list`). Say "missing from the uploads-playlist list", not "gone", unless the ID lookup fails.
