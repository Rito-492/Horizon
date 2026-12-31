import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

const site = process.env.HORIZON_SITE || 'https://rito-492.github.io';
const rawBase = process.env.HORIZON_BASE || '/Horizon/';
const base = ('/' + rawBase.replace(/^\/+|\/+$/g, '') + '/').replace(/\/+/g, '/');

export default defineConfig({
	site,
	base,
	output: 'static',
	compressHTML: true,
	integrations: [
		sitemap({
			filter: (page) => !page.endsWith('/404/') && !page.endsWith('/subscriptions/'),
		}),
	],
});
