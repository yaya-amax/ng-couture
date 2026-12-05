// @ts-check
import { defineConfig } from 'astro/config';

// Preview is hosted on GitHub Pages under /ng-couture/.
// At launch on Cloudflare Pages with the client's domain, set SITE_BASE=/ (or remove `base`).
export default defineConfig({
  site: 'https://yaya-amax.github.io',
  base: process.env.SITE_BASE ?? '/ng-couture',
  trailingSlash: 'ignore',
});
