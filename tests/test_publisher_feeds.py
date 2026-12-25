import asyncio
from datetime import datetime, timezone
import json

import httpx
import pytest

from src.models import RSSSourceConfig
from src.scrapers.rss import RSSScraper

SINCE = datetime(2025, 1, 1, 16, tzinfo=timezone.utc)
GOV = "https://www.gov.cn/zhengce/content/202501/content_100.htm"


async def fetch(monkeypatch, kind, index, details):
    async def safe_request(client, method, url, **kwargs):
        return await client.get(url)

    def reply(request):
        if request.url.host == "example.org":
            return httpx.Response(200, text=index)
        return httpx.Response(200, text=details[str(request.url)])

    monkeypatch.setattr("src.scrapers.publisher_feeds.safe_request", safe_request)
    feed = RSSSourceConfig(name="官网", url="https://example.org/", feed_format=kind,
                           category="domestic", profile="society")
    async with httpx.AsyncClient(transport=httpx.MockTransport(reply)) as client:
        return await RSSScraper([feed], client).fetch(SINCE)


def test_gov_uses_publication_minute_and_only_official_paths(monkeypatch):
    index = json.dumps([dict(URL=url, TITLE="政策", DOCRELPUBTIME="2025-01-02")
                        for url in (GOV, "https://example.net/article", GOV.replace("100", "101"))])
    article = ('<meta name="firstpublishedtime" content="2025-01-02-00:00:00">'
               '<div class="trs_editor_view"><p>原文</p></div>')
    result = asyncio.run(fetch(monkeypatch, "gov_policy", index, {
        GOV: article, GOV.replace("100", "101"): article.replace("02-00:00:00", "01-23:59:59"),
    }))
    entry, = result.items
    assert entry.published_at == SINCE and entry.content == "原文" and not result.failures


def test_weather_keeps_valid_article_after_missing_date(monkeypatch):
    url = "https://news.weather.com.cn/2025/01/123.shtml"
    index = ('<div class="toutiaoright"><div class="newcard">'
             '<a href="http://news.weather.com.cn/2025/01/124.shtml">缺少时间</a>'
             '<a href="http://news.weather.com.cn/2025/01/123.shtml">雨雪</a></div></div>')
    result = asyncio.run(fetch(monkeypatch, "china_weather", index, {
        url.replace("123", "124"): "bad",
        url: '<div class="articleTimeSizeleft"><span>2025-01-02 08:35:12</span></div>'
             '<div class="articleBody"><p>出行</p></div>',
    }))
    entry, = result.items
    assert str(entry.url) == url and entry.metadata["feed_name"] == "官网"
    assert result.status == "partial_failure" and entry.title == "雨雪"


def test_paper_skips_old_stories_and_uses_article_metadata(monkeypatch):
    data = {"list": [dict(contId="10", pubTimeLong=0, name="旧"),
                     dict(contId="11", pubTimeLong=1735776000000, name="新")]}
    index = '<script id="__NEXT_DATA__">' + json.dumps({"props": {"pageProps": {"data": data}}}) + "</script>"
    result = asyncio.run(fetch(monkeypatch, "thepaper", index, {
        "https://www.thepaper.cn/newsDetail_forward_11":
            '<meta property="article:published_time" content="2025-01-02T00:00:00.000Z">'
            '<div class="cententWrap__hash"><p>报道</p></div>',
    }))
    entry, = result.items
    assert entry.title == "新" and entry.content == "报道" and not result.failures


@pytest.mark.parametrize("kind", ["thepaper", "gov_policy", "china_weather"])
def test_invalid_publisher_list_surfaces_failure(monkeypatch, kind):
    result = asyncio.run(fetch(monkeypatch, kind, "<html>Unavailable</html>", {}))
    assert result.status == "failure"


def test_paper_external_syndication_does_not_consume_article_budget(monkeypatch):
    rows = [dict(contId=str(i), pubTimeLong=1735776000000, name="转载",
                 link="https://news.cctv.com/news") for i in range(16)]
    rows.append(dict(contId="100", pubTimeLong=1735776000000, name="报道", link=""))
    data = {"props": {"pageProps": {"data": {"list": rows}}}}
    index = '<script id="__NEXT_DATA__">' + json.dumps(data) + "</script>"
    result = asyncio.run(fetch(monkeypatch, "thepaper", index, {
        "https://www.thepaper.cn/newsDetail_forward_100":
            '<meta property="article:published_time" content="2025-01-02T00:00:00Z">'
            '<div class="contentWrap_hash"><p>正文</p></div>',
    }))
    assert [i.title for i in result.items] == ["报道"]
    assert not result.failures


def test_lmsys_index_uses_publication_date_and_only_local_slugs(monkeypatch):
    post = dict(slug="2025-01-01-sglang", title="SGLang", date="Jan 2, 2025", excerpt="Inference")
    data = json.dumps({"posts": [
        post, post, dict(post, slug="../elsewhere"),
        dict(post, slug="old", date="January 1, 2025 (Updated on January 2)"),
    ]})
    index = "".join(
        f"<script>self.__next_f.push({json.dumps([1, chunk])})</script>"
        for chunk in (data[:24], data[24:])
    )
    result = asyncio.run(fetch(monkeypatch, "lmsys", index, {}))
    entry, = result.items
    assert str(entry.url) == "https://www.lmsys.org/blog/2025-01-01-sglang/"
    assert entry.content == "Inference"
    assert entry.published_at == datetime(2025, 1, 2, tzinfo=timezone.utc)
    assert len(result.failures) == 1


def test_juya_splits_only_current_story_bodies(monkeypatch):
    body = """<h3>概览</h3><ul><li><a href="https://example.com/a">重复</a></li></ul>
    <h3><a href="https://example.com/a">模型发布</a> <code>#1</code></h3>
    <blockquote>摘要</blockquote><p>详情</p><p>相关链接：</p>
    <h3><a href="https://example.com/b">工具更新</a></h3><p>新功能</p>
    <hr><p>查看网页全文</p>"""
    index = f"""<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/">
    <channel><item><pubDate>Thu, 02 Jan 2025 01:00:00 GMT</pubDate>
    <content:encoded><![CDATA[{body}]]></content:encoded></item>
    <item><pubDate>Wed, 01 Jan 2025 01:00:00 GMT</pubDate>
    <content:encoded><![CDATA[{body}]]></content:encoded></item>
    </channel></rss>"""
    result = asyncio.run(fetch(monkeypatch, "juya", index, {}))
    first, second = result.items
    assert not result.failures and first.id != second.id
    assert first.title == "模型发布" and str(first.url) == "https://example.com/a"
    assert first.content == "摘要\n详情"
    assert second.content == "新功能"
