// Horizon 独立站点级配置与 URL 工具函数（单一数据源，兼容 /Horizon/ 与自定义域名 /）。

export const SITE = {
	name: 'Horizon',
	title: 'Horizon',
	tagline: 'AI 驱动的每日中文早晚报',
	description: 'AI 驱动的每日中文早晚报，涵盖 AI、开发开源、消费科技、生活、国内与国际资讯。',
	repo: 'https://github.com/Rito-492/Horizon',
	author: 'Rito-492',
	maintainerUrl: 'https://rito-492.github.io/',
	maintainerGithub: 'https://github.com/Rito-492',
} as const;

export const LICENSE = {
	name: 'MIT License',
	url: 'https://github.com/Rito-492/Horizon/blob/main/LICENSE',
	deedUrl: 'https://github.com/Rito-492/Horizon/blob/main/LICENSE',
} as const;

/** 返回规范化的站点基础路径（始终以 "/" 开头并结尾，例如 "/Horizon/" 或 "/"）。 */
export function basePath(): string {
	const raw = import.meta.env.BASE_URL || '/';
	const trimmed = raw.replace(/^\/+|\/+$/g, '');
	return trimmed ? `/${trimmed}/` : '/';
}

/** 拼接站内相对路径，兼容子路径与根路径部署。 */
export function sitePath(subpath = ''): string {
	const clean = subpath.replace(/^\/+/, '');
	return clean ? basePath() + clean : basePath();
}

/** 生成绝对 URL（用于 canonical、OG、RSS、Atom、sitemap、robots.txt）。 */
export function absoluteUrl(subpath: string, site?: URL | string): string {
	const origin = site ? String(site) : 'https://rito-492.github.io';
	return new URL(sitePath(subpath), origin).href;
}

/** 剥离 basePath 和末尾斜杠，返回用于导航高亮判断的相对路由。 */
export function relativeRoute(pathname: string): string {
	const base = basePath();
	const normalized = pathname.startsWith('/') ? pathname : '/' + pathname;
	let rest = normalized;
	if (base !== '/' && normalized.startsWith(base)) {
		rest = normalized.slice(base.length);
	} else if (base !== '/' && normalized === base.slice(0, -1)) {
		rest = '';
	} else if (base === '/') {
		rest = normalized.slice(1);
	}
	return rest.replace(/^\/+|\/+$/g, '');
}
