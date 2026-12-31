import { getCollection } from 'astro:content';
import { SITE, sitePath } from '../../config';
import type { Digest } from './schema';

// 日期版与早晚版共用相对路径作为版次键，例如 2026-12-15 或 2026-12-16/pm。
export function issueKey(d: Digest) {
	return d.date + (d.edition ? '/' + d.edition : '');
}

export function issueLabel(key: string) {
	const [date, edition] = key.split('/');
	return edition ? date + ' ' + edition.toUpperCase() : date;
}

export function editionSlotLabel(edition?: 'am' | 'pm'): string {
	if (edition === 'am') return '早报';
	if (edition === 'pm') return '晚报';
	return '日报';
}

export function editionPath(key?: string) {
	return sitePath(key ? key + '/' : '');
}

export function formatBeijingTime(iso?: string): string | null {
	if (!iso) return null;
	const parsed = new Date(iso);
	if (Number.isNaN(parsed.getTime())) return null;
	return new Intl.DateTimeFormat('zh-CN', {
		timeZone: 'Asia/Shanghai',
		hour: '2-digit',
		minute: '2-digit',
		hour12: false,
	}).format(parsed);
}

export function digestDescription(d: Digest): string {
	if (!d.items.length) return SITE.description;
	const slot = editionSlotLabel(d.edition);
	const prefix = `${d.date} ${slot}：`;
	const headlines = d.items
		.slice(0, 3)
		.map((i) => i.title.trim())
		.filter(Boolean)
		.join('；');
	const full = prefix + headlines;
	return full.length > 120 ? full.slice(0, 117) + '…' : full;
}

export async function archive() {
	const entries = await getCollection('horizon');
	return entries.map((e) => e.data).sort((a, b) => issueKey(b).localeCompare(issueKey(a)));
}

export function groupsFor(edition: Digest) {
	const groups = new Map<string, Digest['items']>();
	for (const item of edition.items) {
		const key = item.section || item.profile;
		if (!groups.has(key)) groups.set(key, []);
		groups.get(key)!.push(item);
	}
	return Array.from(groups, ([profile, items]) => ({
		alert: profile === 'arch',
		id: 'group-' + encodeURIComponent(profile),
		title: items[0].group || (profile === 'arch' ? 'Arch 手动干预' : profile),
		items,
	})).sort((a, b) => Number(b.alert) - Number(a.alert));
}

export interface ArchiveStats {
	editionCount: number;
	dayCount: number;
	totalFetched: number;
	totalSelected: number;
	deepCount: number;
	focusCount: number;
	briefCount: number;
	oldestDate: string | null;
	newestDate: string | null;
}

export function archiveStats(editions: Digest[]): ArchiveStats {
	const days = new Set<string>();
	let totalFetched = 0;
	let totalSelected = 0;
	let deepCount = 0;
	let focusCount = 0;
	let briefCount = 0;

	for (const d of editions) {
		days.add(d.date);
		totalFetched += d.total;
		totalSelected += d.selected;
		for (const item of d.items) {
			if (item.reading === 'deep') deepCount++;
			else if (item.reading === 'focus') focusCount++;
			else if (item.reading === 'brief') briefCount++;
		}
	}

	const sortedDays = [...days].sort();
	return {
		editionCount: editions.length,
		dayCount: days.size,
		totalFetched,
		totalSelected,
		deepCount,
		focusCount,
		briefCount,
		oldestDate: sortedDays[0] ?? null,
		newestDate: sortedDays[sortedDays.length - 1] ?? null,
	};
}

export interface ArchiveDayGroup {
	date: string;
	editions: Digest[];
	totalSelected: number;
}

export interface ArchiveMonthGroup {
	month: string;
	days: ArchiveDayGroup[];
	editionCount: number;
	totalSelected: number;
}

export function groupArchiveByDay(editions: Digest[]): ArchiveMonthGroup[] {
	const months = new Map<string, Map<string, Digest[]>>();
	for (const digest of editions) {
		const month = digest.date.slice(0, 7);
		if (!months.has(month)) months.set(month, new Map());
		const dayMap = months.get(month)!;
		if (!dayMap.has(digest.date)) dayMap.set(digest.date, []);
		dayMap.get(digest.date)!.push(digest);
	}

	const slotRank = (d: Digest) => (d.edition === 'pm' ? 0 : d.edition === 'am' ? 1 : 2);

	return [...months.entries()]
		.sort((a, b) => b[0].localeCompare(a[0]))
		.map(([month, dayMap]) => {
			const days = [...dayMap.entries()]
				.sort((a, b) => b[0].localeCompare(a[0]))
				.map(([date, list]) => {
					const sorted = [...list].sort((a, b) => slotRank(a) - slotRank(b));
					return {
						date,
						editions: sorted,
						totalSelected: sorted.reduce((acc, item) => acc + item.selected, 0),
					};
				});
			return {
				month,
				days,
				editionCount: days.reduce((acc, d) => acc + d.editions.length, 0),
				totalSelected: days.reduce((acc, d) => acc + d.totalSelected, 0),
			};
		});
}

const sources: Record<string, string> = {
	hackernews: 'Hacker News',
	rss: 'RSS',
	telegram: 'Telegram',
	reddit: 'Reddit',
	github: 'GitHub',
	twitter: 'X',
};
export const sourceLabel = (key: string) => (Object.hasOwn(sources, key) ? sources[key] : key);
