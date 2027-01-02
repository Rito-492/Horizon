// Horizon Pages API v1. Only public, Chinese editions are served.
export type Reading = 'deep' | 'focus' | 'brief'
export type Counts = Record<string, number>
export interface Manifest {
  schema_version: 1
  language: 'zh'
  revision: string
  latest: string | null
  months: string[]
  checksums: Record<string, string>
}

export interface Run {
  generated_at: string
  candidates: number
  analysis_failures: number
  by_section: Counts
  passed_by_section: Counts
  attempted_by_section: Counts
  passed: number
  deduplicated: number
  attempted: number
  failed: number
  collectors: Array<{
    name: string
    status: 'success' | 'empty' | 'partial_failure' | 'failure'
    fetched: number
  }>
}

export interface Article {
  id: string
  article_id: string
  source_id: string
  edition_id: string
  revision: string
  anchor: string
  profile: string
  section: string | null
  reading: Reading | null
  group: string
  title: string
  score: number | null
  category: string | null
  tags: string[]
  source_type: string
  source: string
  published_at: string
  url: string | null
  discussion_url: string | null
  summary: string
  sections: Array<{ title: string, content: string }>
  references: Array<{ title: string, url: string | null }>
}

export interface Edition {
  schema_version: 1
  language: 'zh'
  date: string
  edition: 'am' | 'pm' | null
  edition_id: string
  total: number
  selected: number
  run: Run | null
  items: Article[]
}

export type Latest = Edition | null
export type IndexEntry = Omit<Edition, 'items' | 'schema_version'> & { path: string, sha256: string }
export type DigestIndex = { schema_version: 1, entries: IndexEntry[] }
export type ArticleDetail = {
  article: Article
  appearances: Pick<Article, 'id' | 'edition_id' | 'anchor' | 'revision'>[]
}
export type SearchRow = Pick<Article, 'article_id' | 'edition_id' | 'title' | 'source_id'
  | 'section' | 'tags' | 'reading' | 'summary'>
export type Stats = { editions: number, unique_articles: number, appearances: number, reading: Counts }
