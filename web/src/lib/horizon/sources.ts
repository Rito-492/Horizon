import { existsSync, readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import type { Digest } from './schema';

export type SourceChannel = 'rss' | 'hackernews' | 'reddit' | 'telegram' | 'github';

export interface SourceEntry {
	id: string;
	channel: SourceChannel;
	kindLabel: string;
	name: string;
	url: string | null;
	enabled: boolean;
	category: string;
	profiles: string[];
	detail?: string;
	archiveCount: number;
	lastSeen: string | null;
}

export interface DigestPolicy {
	morningLimit: number;
	eveningLimit: number;
	newsSoftPercent: number;
	timeWindowHours: number;
	minimumGrade: string;
	twiceDaily: boolean;
}

export const CHANNEL_META: ReadonlyArray<{
	id: SourceChannel;
	label: string;
	description: string;
}> = [
	{ id: 'rss', label: 'RSS & Official', description: 'RSS / Atom 订阅与官网栏目' },
	{ id: 'hackernews', label: 'Hacker News', description: '技术社区热门讨论' },
	{ id: 'reddit', label: 'Reddit', description: 'AI 与开源垂直社区' },
	{ id: 'telegram', label: 'Telegram', description: '公开快讯频道' },
	{ id: 'github', label: 'GitHub Releases', description: '重点开源项目版本动态' },
];

function safeHttpUrl(raw?: string | null): string | null {
	if (!raw) return null;
	try {
		const url = new URL(raw);
		if ((url.protocol === 'http:' || url.protocol === 'https:') && !url.username && !url.password) {
			return url.href;
		}
	} catch {
		return null;
	}
	return null;
}

function toProfiles(value: unknown): string[] {
	if (Array.isArray(value)) return value.filter((v): v is string => typeof v === 'string');
	if (typeof value === 'string' && value.trim()) return [value.trim()];
	return [];
}

function resolveOptionalPath(envVar: string, fallbackRelative: string): string {
	const raw = process.env[envVar] || fallbackRelative;
	return resolve(process.cwd(), raw);
}

interface RawSourcesConfig {
	rss?: Array<{
		name: string;
		url?: string;
		feed_format?: string;
		enabled?: boolean;
		category?: string;
		profile?: string | string[];
		content_extractor?: string;
	}>;
	github?: Array<{
		type?: string;
		owner?: string;
		repo?: string;
		username?: string;
		enabled?: boolean;
		category?: string;
		profile?: string | string[];
	}>;
	hackernews?: {
		enabled?: boolean;
		fetch_top_stories?: number;
		min_score?: number;
		category?: string;
		profile?: string | string[];
	};
	reddit?: {
		enabled?: boolean;
		subreddits?: Array<{
			subreddit: string;
			enabled?: boolean;
			sort?: string;
			time_filter?: string;
			fetch_limit?: number;
			category?: string;
			profile?: string | string[];
		}>;
		users?: Array<{
			username: string;
			enabled?: boolean;
			category?: string;
			profile?: string | string[];
		}>;
	};
	telegram?: {
		enabled?: boolean;
		channels?: Array<{
			channel: string;
			enabled?: boolean;
			fetch_limit?: number;
			category?: string;
			profile?: string | string[];
		}>;
	};
}

export function loadSources(editions: Digest[]): SourceEntry[] {
	const path = resolveOptionalPath('HORIZON_SOURCES', '../data/sources.json');
	if (!existsSync(path)) return [];
	const raw = JSON.parse(readFileSync(path, 'utf8')) as RawSourcesConfig;

	const entries: SourceEntry[] = [];

	for (const feed of raw.rss ?? []) {
		const isRss = !feed.feed_format || feed.feed_format === 'rss' || feed.feed_format === 'juya';
		const detailParts: string[] = [];
		if (feed.feed_format && feed.feed_format !== 'rss') detailParts.push(feed.feed_format);
		if (feed.content_extractor) detailParts.push(feed.content_extractor);
		entries.push({
			id: `rss-${entries.length}`,
			channel: 'rss',
			kindLabel: isRss ? 'RSS' : '官网栏目',
			name: feed.name,
			url: safeHttpUrl(feed.url),
			enabled: feed.enabled !== false,
			category: feed.category ?? '',
			profiles: toProfiles(feed.profile),
			detail: detailParts.length ? detailParts.join(' · ') : undefined,
			archiveCount: 0,
			lastSeen: null,
		});
	}

	if (raw.hackernews) {
		const hn = raw.hackernews;
		entries.push({
			id: 'hackernews-top',
			channel: 'hackernews',
			kindLabel: 'Hacker News',
			name: 'Top Stories',
			url: 'https://news.ycombinator.com/',
			enabled: hn.enabled !== false,
			category: hn.category ?? 'tech-community',
			profiles: toProfiles(hn.profile),
			detail: hn.fetch_top_stories ? `Top ${hn.fetch_top_stories}` : undefined,
			archiveCount: 0,
			lastSeen: null,
		});
	}

	const redditEnabled = raw.reddit?.enabled !== false;
	for (const sub of raw.reddit?.subreddits ?? []) {
		const detail = [
			sub.sort,
			sub.fetch_limit ? `${sub.fetch_limit}/${sub.time_filter || 'day'}` : '',
		]
			.filter(Boolean)
			.join(' · ');
		entries.push({
			id: `reddit-r-${sub.subreddit}`,
			channel: 'reddit',
			kindLabel: 'Reddit',
			name: `r/${sub.subreddit}`,
			url: `https://www.reddit.com/r/${encodeURIComponent(sub.subreddit)}/`,
			enabled: redditEnabled && sub.enabled !== false,
			category: sub.category ?? 'community',
			profiles: toProfiles(sub.profile),
			detail: detail || undefined,
			archiveCount: 0,
			lastSeen: null,
		});
	}
	for (const user of raw.reddit?.users ?? []) {
		entries.push({
			id: `reddit-u-${user.username}`,
			channel: 'reddit',
			kindLabel: 'Reddit',
			name: `u/${user.username}`,
			url: `https://www.reddit.com/user/${encodeURIComponent(user.username)}/`,
			enabled: redditEnabled && user.enabled !== false,
			category: user.category ?? 'community',
			profiles: toProfiles(user.profile),
			archiveCount: 0,
			lastSeen: null,
		});
	}

	const tgEnabled = raw.telegram?.enabled !== false;
	for (const ch of raw.telegram?.channels ?? []) {
		entries.push({
			id: `telegram-${ch.channel}`,
			channel: 'telegram',
			kindLabel: 'Telegram',
			name: `@${ch.channel}`,
			url: `https://t.me/s/${encodeURIComponent(ch.channel)}`,
			enabled: tgEnabled && ch.enabled !== false,
			category: ch.category ?? 'flash',
			profiles: toProfiles(ch.profile),
			detail: ch.fetch_limit ? `Recent ${ch.fetch_limit}` : undefined,
			archiveCount: 0,
			lastSeen: null,
		});
	}

	for (const repo of raw.github ?? []) {
		const displayName = repo.username
			? `@${repo.username}`
			: [repo.owner, repo.repo].filter(Boolean).join('/');
		const ghUrl = repo.username
			? `https://github.com/${encodeURIComponent(repo.username)}`
			: repo.owner && repo.repo
				? `https://github.com/${encodeURIComponent(repo.owner)}/${encodeURIComponent(repo.repo)}/releases`
				: null;
		entries.push({
			id: `github-${displayName}`,
			channel: 'github',
			kindLabel: 'GitHub',
			name: displayName,
			url: safeHttpUrl(ghUrl),
			enabled: repo.enabled !== false,
			category: repo.category ?? 'open-source',
			profiles: toProfiles(repo.profile),
			detail: repo.type || undefined,
			archiveCount: 0,
			lastSeen: null,
		});
	}

	// 将已加载的归档数据按来源精确汇总，便于了解各源的实际产出。
	const recordHit = (entry: SourceEntry, date: string) => {
		entry.archiveCount++;
		if (!entry.lastSeen || date > entry.lastSeen) entry.lastSeen = date;
	};

	const rssByName = new Map(
		entries.filter((e) => e.channel === 'rss').map((e) => [e.name.trim().toLowerCase(), e]),
	);
	const hnEntry = entries.find((e) => e.channel === 'hackernews');
	const tgByName = new Map(
		entries
			.filter((e) => e.channel === 'telegram')
			.map((e) => [e.name.replace(/^@/, '').toLowerCase(), e]),
	);
	const redditEntries = entries.filter((e) => e.channel === 'reddit');
	const githubEntries = entries.filter((e) => e.channel === 'github');

	for (const edition of editions) {
		for (const item of edition.items) {
			const src = item.source.trim().toLowerCase();
			if (item.source_type === 'rss') {
				const hit = rssByName.get(src);
				if (hit) recordHit(hit, edition.date);
			} else if (item.source_type === 'hackernews') {
				if (hnEntry) recordHit(hnEntry, edition.date);
			} else if (item.source_type === 'telegram') {
				const hit = tgByName.get(src.replace(/^@/, ''));
				if (hit) recordHit(hit, edition.date);
			} else if (item.source_type === 'reddit') {
				const hit = redditEntries.find((e) => {
					const bare = e.name.replace(/^[ru]\//, '').toLowerCase();
					return src.includes(bare);
				});
				if (hit) recordHit(hit, edition.date);
			} else if (item.source_type === 'github') {
				const urlLower = (item.url ?? '').toLowerCase();
				const hit = githubEntries.find((e) => {
					const parts = e.name.toLowerCase().split('/');
					const repoName = parts[1] ?? parts[0];
					return (
						(repoName && src.includes(repoName)) ||
						(e.name.includes('/') && urlLower.includes(e.name.toLowerCase()))
					);
				});
				if (hit) recordHit(hit, edition.date);
			}
		}
	}

	return entries;
}

export function readDigestPolicy(): DigestPolicy {
	const fallback: DigestPolicy = {
		morningLimit: 20,
		eveningLimit: 15,
		newsSoftPercent: 60,
		timeWindowHours: 24,
		minimumGrade: 'B',
		twiceDaily: true,
	};
	const path = resolveOptionalPath('HORIZON_CONFIG', '../data/config.github.json');
	if (!existsSync(path)) return fallback;
	try {
		const raw = JSON.parse(readFileSync(path, 'utf8')) as {
			collection?: { time_window_hours?: number };
			digest?: {
				twice_daily?: boolean;
				morning_limit?: number;
				evening_limit?: number;
				news_soft_percent?: number;
				minimum_grade?: string;
			};
		};
		return {
			morningLimit: raw.digest?.morning_limit ?? fallback.morningLimit,
			eveningLimit: raw.digest?.evening_limit ?? fallback.eveningLimit,
			newsSoftPercent: raw.digest?.news_soft_percent ?? fallback.newsSoftPercent,
			timeWindowHours: raw.collection?.time_window_hours ?? fallback.timeWindowHours,
			minimumGrade: raw.digest?.minimum_grade ?? fallback.minimumGrade,
			twiceDaily: raw.digest?.twice_daily ?? fallback.twiceDaily,
		};
	} catch {
		return fallback;
	}
}
