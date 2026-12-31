import rss from '@astrojs/rss';
import type { APIContext } from 'astro';
import { SITE, absoluteUrl } from '../config';
import { archive, editionSlotLabel, groupsFor, issueKey, issueLabel } from '../lib/horizon/archive';

export async function GET(context: APIContext) {
	const editions = (await archive()).slice(0, 30);
	const site = absoluteUrl('', context.site);
	return rss({
		title: `${SITE.name} · 每日资讯`,
		description: SITE.description,
		site,
		customData: '<language>zh-CN</language>',
		items: editions.map((d) => {
			const time = d.edition === 'pm' ? '20:00:00' : d.edition === 'am' ? '08:00:00' : '00:00:00';
			const key = issueKey(d);
			const groups = groupsFor(d);
			const summary = groups.length
				? groups.map((g) => `【${g.title}】${g.items.map((i) => i.title).join('；')}`).join('\n')
				: '本期暂无精选资讯。';
			return {
				title: `${SITE.name} · ${issueLabel(key)} ${editionSlotLabel(d.edition)}`,
				link: absoluteUrl(key + '/', context.site),
				pubDate: new Date(`${d.date}T${time}+08:00`),
				description: summary,
			};
		}),
	});
}
