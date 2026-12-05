# NG Couture website

Catalog site for NG Couture, a Pakistani designer-wear boutique in Houston, TX.
Built with Astro (static HTML, no server).

- **Preview:** https://yaya-amax.github.io/ng-couture/ (noindex, sample prices)
- **Edit business details:** `site/src/data/site.ts` (phone, WhatsApp, exhibitions, reviews, preview flag)
- **Edit products:** `site/src/data/products.json`, then `python scripts/process_images.py`
- **Run locally:** `cd site && npm install && npx astro dev`
- **Deploy preview:** `bash scripts/deploy.sh`

## Launch checklist (Cloudflare Pages)
1. Set `preview: false` in `site.ts` (removes the ribbon and the noindex tag).
2. Build with `SITE_BASE=/` and set `site` in `astro.config.mjs` to the real domain.
3. Replace sample prices, confirm WhatsApp number, swap in the original logo file.

## Windows note
Smart App Control blocks Rollup's native binary, so `package.json` overrides `rollup`
with `@rollup/wasm-node`. Astro is pinned to v5 because v7's markdown engine ships
another unsigned native binary.
