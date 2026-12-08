---
name: app-ui-rules
description: Vincent's standing UI rules for the show.shipshit.dev producer app
---

From 6 Nov 2026. Check every new page against these before shipping. Route layout is in the show repo's `.agents/memory/architecture.md`.

- All filters and sorts are shadcn dropdowns (`FilterSelect` / `LinkFilterSelect` in `apps/app/src/components/FilterSelect.tsx`). No pill, chip, segmented or tab rows for filtering anywhere (Vincent: "all filters should be a fucking dropdown").
- Lists of visual things are one masonry grid with a dropdown filter, not stacked sections or separate pages per type (Content, Assets). Small gaps between cards. Content defaults to Videos.
- Episode (livestream) pages: Talking points, Resources, Posts and Transcript live in the left sidebar as nested items, not a tab bar.
- Talking points: short bullets only, no full sentences, no stage directions ("open the timeline", "budget: 3 minutes", "avoid..."). Vincent does not read prose during a live.
- Resources: links only.
- The live announcement tweet belongs on the episode's Posts page.

**Why.** Vincent wants a simple app he can scan at a glance, especially during a livestream.
