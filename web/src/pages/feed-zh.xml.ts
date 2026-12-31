import type { APIRoute } from 'astro';
import { SITE, absoluteUrl } from '../config';
import { archive, editionSlotLabel, groupsFor, issueKey, issueLabel } from '../lib/horizon/archive';

function escapeXml(value: string): string {
	return value
		.replace(/&/g, '&amp;')
		.replace(/</g, '&lt;')
		.replace(/>/g, '&gt;')
		.replace(/"/g, '&quot;')
		.replace(/'/g, '&apos;');
}

function escapeCdata(html: string): string {
	return html.replace(/]]>/g, ']]]]><![CDATA[');
}

export const GET: APIRoute = async (context) => {
	const editions = (await archive()).slice(0, 14);
	const siteUrl = absoluteUrl('', context.site);
	const selfUrl = absoluteUrl('feed-zh.xml', context.site);

	const editionTime = (d: (typeof editions)[number]) =>
		d.run?.generated_at ??
		`${d.date}T${d.edition === 'pm' ? '20:00:00' : d.edition === 'am' ? '08:00:00' : '00:00:00'}+08:00`;

	const updated = editions[0] ? editionTime(editions[0]) : new Date().toISOString();

	const entries = editions
		.map((d) => {
			const key = issueKey(d);
			const link = absoluteUrl(key + '/', context.site);
			const title = `${SITE.name} · ${issueLabel(key)} ${editionSlotLabel(d.edition)}`;
			const groups = groupsFor(d);

			const html = groups.length
				? groups
						.map((g) => {
							const list = g.items
								.map((item) => {
									const safeTitle = escapeXml(item.title);
									const heading = item.url
										? `<a href="${escapeXml(item.url)}">${safeTitle}</a>`
										: safeTitle;
									const text = (
										item.summary?.trim() ||
										item.sections.find((s) => s.content.trim())?.content.trim() ||
										''
									).trim();
									const summary = text ? `<p>${escapeXml(text)}</p>` : '';
									const anchorLink = `${link}#news-${item.id}`;
									return `<li><strong>${heading}</strong> (<a href="${escapeXml(anchorLink)}">站内锚点</a>)${summary}</li>`;
								})
								.join('');
							return `<h2>${escapeXml(g.title)}</h2><ul>${list}</ul>`;
						})
						.join('')
				: '<p>本期暂无精选资讯。</p>';

			return `  <entry>
    <title>${escapeXml(title)}</title>
    <link href="${escapeXml(link)}" />
    <updated>${escapeXml(new Date(editionTime(d)).toISOString())}</updated>
    <id>${escapeXml(link)}</id>
    <content type="html"><![CDATA[${escapeCdata(html)}]]></content>
  </entry>`;
		})
		.join('\n');

	const xml = `<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <title>${escapeXml(`${SITE.name} - 中文摘要`)}</title>
  <subtitle>${escapeXml(SITE.description)}</subtitle>
  <author><name>${escapeXml(SITE.name)}</name></author>
  <link href="${escapeXml(selfUrl)}" rel="self" type="application/atom+xml" />
  <link href="${escapeXml(siteUrl)}" rel="alternate" type="text/html" />
  <updated>${escapeXml(new Date(updated).toISOString())}</updated>
  <id>${escapeXml(siteUrl)}</id>
${entries}
</feed>
`;

	return new Response(xml, {
		headers: { 'Content-Type': 'application/atom+xml; charset=utf-8' },
	});
};
