import httpx

from collector.config import Feed
from collector.fetch import FeedEntry
from collector.sites import CODE_MARK, HEAD_CHARS, OMIT_MARK, TAIL_CHARS, clean_title, clip, enrich, site_name

FEED = Feed(id="x", name="X", url="https://example.com/feed", digest="articles", trending=True)


class Response:
    def __init__(self, text):
        self.text = text


class FakeFetcher:
    def __init__(self, json=None, pages=None):
        self.json = json or {}
        self.pages = pages or {}
        self.requests = []

    def get_json(self, url):
        self.requests.append(url)
        if url not in self.json:
            raise httpx.HTTPError("403")
        return self.json[url]

    def get(self, url):
        self.requests.append(url)
        if url not in self.pages:
            raise httpx.HTTPError("404")
        return Response(self.pages[url])


def entry(link, title="題", text="", bookmarks=None):
    return FeedEntry(feed=FEED, title=title, link=link, published=None, text=text, bookmarks=bookmarks)


def test_qiita_uses_the_api_for_body_and_reactions():
    api = "https://qiita.com/api/v2/items/abc123"
    body = "本文" * 300 + "\n```python\nprint(1)\n```\n"
    fetcher = FakeFetcher(json={api: {"title": "API の題", "body": body, "likes_count": 42, "stocks_count": 1, "created_at": "2026-12-22T10:00:00+09:00"}})
    info = enrich(fetcher, entry("https://qiita.com/someone/items/abc123", bookmarks=16))
    assert info.title == "API の題"
    assert info.site == "Qiita" and info.known_site
    assert info.reactions == "いいね 42・ストック 1・ブックマーク 16"
    assert CODE_MARK in info.text and "print(1)" not in info.text
    assert info.published.isoformat() == "2026-12-22T10:00:00+09:00"
    assert fetcher.requests == [api]


def test_zenn_api_and_fallback_to_the_page():
    api = "https://zenn.dev/api/articles/slug-1"
    fetcher = FakeFetcher(json={api: {"article": {"title": "Z", "body_html": "<p>" + "あ" * 600 + "</p><pre>code</pre>", "liked_count": 73, "published_at": "2026-12-22T01:00:00.000+09:00"}}})
    info = enrich(fetcher, entry("https://zenn.dev/someone/articles/slug-1"))
    assert info.reactions == "いいね 73" and CODE_MARK in info.text

    page = "<html><head><title>ページの題 - Qiita</title></head><body><main>" + "<p>" + "い" * 700 + "</p></main></body></html>"
    url = "https://qiita.com/someone/items/def456"
    info = enrich(FakeFetcher(pages={url: page}), entry(url, title="化け\ufffdた題"))
    assert len(info.text) >= 600
    assert info.title == "ページの題"
    assert info.reactions == ""


def test_other_sites_keep_feed_text_when_long_enough():
    fetcher = FakeFetcher()
    info = enrich(fetcher, entry("https://tech.example.co.jp/entry/1", text="う" * 800, bookmarks=5))
    assert fetcher.requests == []
    assert (info.site, info.known_site) == ("tech.example.co.jp", False)
    assert info.reactions == "ブックマーク 5"


def test_helpers():
    assert site_name("https://www.docswell.com/s/a/b") == ("Docswell", True)
    assert site_name("https://www.example.com/x") == ("example.com", False)
    assert clean_title("2026\x0bまとめ | ドクセル") == "2026 まとめ"
    long = "a" * (HEAD_CHARS + TAIL_CHARS + 10)
    assert clip(long) == "a" * HEAD_CHARS + OMIT_MARK + "a" * TAIL_CHARS
    assert clip("short") == "short"
