import type { APIRoute } from 'astro';
import { archive, issueKey } from '../lib/horizon/archive';

export interface SearchRow {
	id: string;
	key: string;
	date: string;
	edition?: 'am' | 'pm';
	group: string;
	reading?: 'deep' | 'focus' | 'brief';
	source: string;
	title: string;
	summary: string;
	tags: string[];
}

export const GET: APIRoute = async () => {
	const editions = await archive();
	const rows: SearchRow[] = [];

	for (const d of editions) {
		const key = issueKey(d);
		for (const item of d.items) {
			const rawSummary = (
				item.summary?.trim() ||
				item.sections.find((s) => s.content.trim())?.content.trim() ||
				''
			).replace(/\s+/g, ' ');
			rows.push({
				id: item.id,
				key,
				date: d.date,
				edition: d.edition,
				group: item.group || item.section || item.profile,
				reading: item.reading,
				source: item.source && item.source !== 'unknown' ? item.source : item.source_type,
				title: item.title,
				summary: rawSummary.length > 140 ? rawSummary.slice(0, 139) + '…' : rawSummary,
				tags: [...new Set(item.tags)],
			});
		}
	}

	return new Response(JSON.stringify(rows), {
		headers: { 'Content-Type': 'application/json; charset=utf-8' },
	});
};
