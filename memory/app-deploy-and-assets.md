---
name: app-deploy-and-assets
description: Production-write gotchas for show.shipshit.dev and the Library > Assets push
---

From Nov 2026; re-verify before relying on it. Architecture is in the show repo's `CLAUDE.md` and `.agents/memory/architecture.md`.

## Deploy and production writes

- Vercel auto-deploys Production on every `master` merge (squash). To redeploy, merge to master.
- The Studio's `apps/app/.env.local` sets `THUMBNAIL_LAB_DIR`, so scripts default to the filesystem backend. For a production write set `PRODUCER_STORAGE=redis`, unset `THUMBNAIL_LAB_DIR` and set `VERCEL_ENV=production`. The exception is `thumbnail-resources:push` (below).
- The production Lab is the source of truth; local Lab edits do not sync to it. Prod items changed since a seed must never be overwritten: re-run the dry run right before any apply.
- Vercel CLI (7 Nov): the show checkout is not linked, so link a temp dir with `--cwd` rather than writing `.vercel/` into the repo. The auto-mode classifier blocks `vercel env add` unless Vincent types the exact change in the thread, and `vercel redeploy` counts as a production deploy. Vault rule: no Vercel CLI without his OK.
- The CDN bucket `cdn.shipshit.dev` is in us-west-1. Thumbnail versions are at `shipshitshow/thumbnails/<id>/<sha256>.jpg`. Write profiles are in [machines and access](../production/machines-and-access.md).
- Branch deletion (16 Nov): cloud threads could not delete remote branches (the REST delete returned 403 through the proxy). If it still does, list the verified branches and hand Vincent the `git push origin --delete ...` line.

## Library > Assets

- Production `/library/assets` reads the Redis key `sss:production:v1:thumbnail-resources` (since show PR 200, 6 Nov). Files live at `https://cdn.shipshit.dev/shipshitshow/resources/<sha256>.<ext>`. A local Lab reads `THUMBNAIL_LAB_DIR/resources/`.
- Push from the Studio show checkout (`apps/app`): `bun run thumbnail-resources:push` is a preview. Add `--upload` to copy with the write profile. Then run `PRODUCER_STORAGE=redis VERCEL_ENV=production bun run thumbnail-resources:push --commit` to check the CDN and write the manifest. `--skip <regex>` leaves files out. Exclude any host (Vincent or Mitchell) photos.
- Keep `THUMBNAIL_LAB_DIR` set for the push (the CLI reads local files), unlike the production-write rule above.
- Studio `.env.local` values are quoted: strip quotes when exporting.
- Rerun the push after adding assets locally. Check the Library for the current set.
