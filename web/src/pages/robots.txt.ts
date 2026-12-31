import type { APIRoute } from 'astro';
import { absoluteUrl } from '../config';

export const GET: APIRoute = (context) => {
	const sitemapUrl = absoluteUrl('sitemap-index.xml', context.site);
	const body = `User-agent: *\nAllow: /\n\nSitemap: ${sitemapUrl}\n`;
	return new Response(body, {
		headers: { 'Content-Type': 'text/plain; charset=utf-8' },
	});
};
