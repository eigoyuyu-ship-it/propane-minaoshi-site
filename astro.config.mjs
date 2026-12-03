// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Production URL: Cloudflare Pages project "propane-minaoshi". If a custom domain is attached later, update
// `site` to that domain so canonical/sitemap URLs follow it.
export default defineConfig({
  site: 'https://propane-minaoshi.pages.dev',
  trailingSlash: 'always',
  integrations: [sitemap()],
});
