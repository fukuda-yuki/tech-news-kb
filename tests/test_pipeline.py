from datetime import datetime

import httpx
import yaml

from collector import JST
from collector.config import DigestGuides, FeedsConfig, Feed, Settings
from collector.fetch import parse_feed
from collector.pipeline import rejudge, run
from collector.state import FeedState, SkipList, TagCandidates
from collector.summarize import DummySummarizer, RawSummary, SummaryError

NOW = datetime(2026, 12, 1, 6, 0, tzinfo=JST)
FEED = Feed(id="sample", name="Sample Blog", url="https://example.com/feed")


class FakeFetcher:
    def __init__(self, xml: bytes):
        self.xml = xml
        self.article_requests = []

    def fetch_feed(self, feed):
        return parse_feed(feed, self.xml)

    def fetch_article_text(self, url):
        self.article_requests.append(url)
        return ""


def do_run(tmp_path, fetcher, summarizer, taxonomy, **kw):
    return run(
        feeds_config=FeedsConfig(settings=Settings(max_items_per_run=50, lookback_days=7), feeds=[kw.pop("feed", FEED)]),
        taxonomy=taxonomy,
        fetcher=fetcher,
        summarizer=summarizer,
        out_dir=tmp_path / "articles",
        feed_state=FeedState(tmp_path / "state/feeds.json"),
        tag_candidates=kw.pop("tag_candidates", TagCandidates(tmp_path / "state/tag-candidates.json")),
        now=NOW,
        **kw,
    )


def front_matter(path):
    text = path.read_text(encoding="utf-8")
    return yaml.safe_load(text.split("---\n")[1])


def test_dry_run_writes_markdown_within_lookback(tmp_path, taxonomy, sample_feed_xml):
    fetcher = FakeFetcher(sample_feed_xml)
    result = do_run(tmp_path, fetcher, DummySummarizer(taxonomy), taxonomy)
    assert len(result.written) == 2  # 7 日より古い記事は取り込まない
    fms = {front_matter(p)["original_title"]: front_matter(p) for p in result.written}
    copilot = fms["Copilot agent mode in VS Code"]
    assert copilot["sources"] == ["Sample Blog"]
    assert copilot["model"] == "dry-run"
    assert "GitHub Copilot" in copilot["technologies"]
    # 本文が短い記事だけ記事ページを取りにいく
    assert fetcher.article_requests == ["https://example.com/posts/dotnet-11-preview-1#comments"]


def test_second_run_creates_no_duplicates(tmp_path, taxonomy, sample_feed_xml):
    fetcher = FakeFetcher(sample_feed_xml)
    do_run(tmp_path, fetcher, DummySummarizer(taxonomy), taxonomy)
    second = do_run(tmp_path, fetcher, DummySummarizer(taxonomy), taxonomy)
    assert second.written == []
    assert second.skipped_existing == 2
    articles = [p for p in (tmp_path / "articles").rglob("*.md") if not p.name.startswith("_")]
    assert len(articles) == 2


def test_limit_defers_the_rest(tmp_path, taxonomy, sample_feed_xml):
    result = do_run(tmp_path, FakeFetcher(sample_feed_xml), DummySummarizer(taxonomy), taxonomy, max_items=1)
    assert len(result.written) == 1
    assert result.deferred == 1
    # 古い順に処理する
    assert front_matter(result.written[0])["original_title"] == "Copilot agent mode in VS Code"


class OffTaxonomySummarizer:
    model = "fake"

    def summarize(self, title, url, text):
        return RawSummary(
            title_ja="日本語",
            summary_ja="要約",
            key_points=["点"],
            category="存在しないカテゴリ",
            technologies=["Rust", "Copilot"],
            new_technology_candidates=["Zig"],
        )


def test_off_taxonomy_values_never_reach_markdown(tmp_path, taxonomy, sample_feed_xml):
    tags = TagCandidates(tmp_path / "state/tag-candidates.json")
    result = do_run(tmp_path, FakeFetcher(sample_feed_xml), OffTaxonomySummarizer(), taxonomy, tag_candidates=tags)
    for path in result.written:
        fm = front_matter(path)
        assert fm["categories"] == []
        assert fm["technologies"] == ["GitHub Copilot"]
    tags.save()
    recorded = tags.as_dict()
    assert recorded["Rust"]["count"] == 2
    assert recorded["Zig"]["count"] == 2


class FailingSummarizer:
    model = "fake"

    def __init__(self):
        self.calls = 0

    def summarize(self, title, url, text):
        self.calls += 1
        raise SummaryError("boom")


def test_failed_articles_are_not_written_and_retry_next_time(tmp_path, taxonomy, sample_feed_xml):
    failing = FailingSummarizer()
    result = do_run(tmp_path, FakeFetcher(sample_feed_xml), failing, taxonomy)
    assert result.written == []
    assert result.failed == 2
    retry = do_run(tmp_path, FakeFetcher(sample_feed_xml), DummySummarizer(taxonomy), taxonomy)
    assert len(retry.written) == 2


def test_consecutive_failures_abort(tmp_path, taxonomy):
    items = "".join(
        f"<item><title>t{i}</title><link>https://example.com/{i}</link>"
        f"<pubDate>Mon, 30 Nov 2026 0{i}:00:00 GMT</pubDate><description>x</description></item>"
        for i in range(5)
    )
    xml = f'<?xml version="1.0"?><rss version="2.0"><channel><title>s</title>{items}</channel></rss>'.encode()
    failing = FailingSummarizer()
    result = do_run(tmp_path, FakeFetcher(xml), failing, taxonomy)
    assert result.aborted
    assert failing.calls == 3


class MultiFeedFetcher:
    """フィードごとに XML か例外を返す。"""

    def __init__(self, by_feed, page_text=""):
        self.by_feed = by_feed
        self.page_text = page_text
        self.feed_requests = []

    def fetch_feed(self, feed):
        self.feed_requests.append(feed.id)
        value = self.by_feed[feed.id]
        if isinstance(value, Exception):
            raise value
        return parse_feed(feed, value)

    def fetch_article_text(self, url):
        return self.page_text


def run_feeds(tmp_path, feeds, fetcher, summarizer, **kw):
    return run(
        feeds_config=FeedsConfig(settings=Settings(), feeds=feeds),
        taxonomy=kw.pop("taxonomy"),
        fetcher=fetcher,
        summarizer=summarizer,
        out_dir=tmp_path / "articles",
        feed_state=FeedState(tmp_path / "state/feeds.json"),
        tag_candidates=TagCandidates(tmp_path / "state/tag-candidates.json"),
        now=NOW,
        **kw,
    )


def test_broken_feed_does_not_stop_others_and_disabled_feed_is_skipped(tmp_path, taxonomy, sample_feed_xml):
    broken = Feed(id="broken", name="Broken", url="https://broken.example/feed")
    paused = Feed(id="paused", name="Paused", url="https://paused.example/feed", enabled=False)
    fetcher = MultiFeedFetcher({"broken": httpx.ConnectError("down"), "sample": sample_feed_xml})
    result = run_feeds(tmp_path, [broken, paused, FEED], fetcher, DummySummarizer(taxonomy), taxonomy=taxonomy)
    assert fetcher.feed_requests == ["broken", "sample"]
    assert result.feed_errors == ["broken"]
    assert len(result.written) == 2


def test_same_article_in_two_feeds_is_written_once(tmp_path, taxonomy, sample_feed_xml):
    mirror = Feed(id="mirror", name="Mirror", url="https://mirror.example/feed")
    fetcher = MultiFeedFetcher({"sample": sample_feed_xml, "mirror": sample_feed_xml})
    result = run_feeds(tmp_path, [FEED, mirror], fetcher, DummySummarizer(taxonomy), taxonomy=taxonomy)
    assert len(result.written) == 2


def test_feed_filter_limits_to_given_ids(tmp_path, taxonomy, sample_feed_xml):
    other = Feed(id="other", name="Other", url="https://other.example/feed")
    fetcher = MultiFeedFetcher({"sample": sample_feed_xml})
    run_feeds(tmp_path, [FEED, other], fetcher, DummySummarizer(taxonomy), taxonomy=taxonomy, feed_ids=["sample"])
    assert fetcher.feed_requests == ["sample"]


class RecordingSummarizer(DummySummarizer):
    def __init__(self, taxonomy):
        super().__init__(taxonomy)
        self.texts = {}

    def summarize(self, title, url, text):
        self.texts[title] = text
        return super().summarize(title, url, text)


def test_short_feed_text_is_replaced_by_article_page(tmp_path, taxonomy, sample_feed_xml):
    page = "Article page body. " * 40
    summarizer = RecordingSummarizer(taxonomy)
    fetcher = MultiFeedFetcher({"sample": sample_feed_xml}, page_text=page)
    run_feeds(tmp_path, [FEED], fetcher, summarizer, taxonomy=taxonomy)
    assert summarizer.texts[".NET 11 Preview 1"] == page
    # 本文が十分長い記事はフィードの本文のまま
    assert summarizer.texts["Copilot agent mode in VS Code"].startswith("GitHub Copilot now supports")


HATENA_RDF = """<?xml version="1.0" encoding="UTF-8"?>
<rdf:RDF xmlns="http://purl.org/rss/1.0/" xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"
 xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:hatena="http://www.hatena.ne.jp/info/xmlns#">
<channel rdf:about="https://b.hatena.ne.jp/hotentry/it"><title>hot</title><link>https://b.hatena.ne.jp/hotentry/it</link></channel>
<item rdf:about="https://tech.example.co.jp/entry/load-test"><title>負荷試験のやり方</title>
 <link>https://tech.example.co.jp/entry/load-test?utm_source=feed</link><description>%s</description>
 <dc:date>2026-06-01T00:00:00Z</dc:date><hatena:bookmarkcount>86</hatena:bookmarkcount></item>
<item rdf:about="https://news.example.com/a"><title>情報漏えいのお知らせ</title>
 <link>https://news.example.com/a</link><description>%s</description>
 <dc:date>2026-11-30T00:00:00Z</dc:date><hatena:bookmarkcount>300</hatena:bookmarkcount></item>
<item rdf:about="https://www.itmedia.example/n"><title>報道</title>
 <link>https://www.itmedia.example/n</link><description>x</description>
 <dc:date>2026-11-30T00:00:00Z</dc:date><hatena:bookmarkcount>50</hatena:bookmarkcount></item>
<item rdf:about="https://slides.example.com/few"><title>ブックマークの少ないスライド</title>
 <link>https://slides.example.com/few</link><description>x</description>
 <dc:date>2026-11-30T00:00:00Z</dc:date><hatena:bookmarkcount>2</hatena:bookmarkcount></item>
<item rdf:about="https://slides.example.com/copilot"><title>Copilot の話（ブックマークは少ない）</title>
 <link>https://slides.example.com/copilot</link><description>%s</description>
 <dc:date>2026-11-30T00:00:00Z</dc:date><hatena:bookmarkcount>3</hatena:bookmarkcount></item>
</rdf:RDF>""" % (("本文" * 300,) * 3)

TREND = Feed(
    id="hatena-it", name="はてなブックマーク IT", url="https://example.com/hot.rss", digest="articles", trending=True,
    min_bookmarks=10, keywords=("Copilot",), exclude_hosts=("itmedia.example",),
)
GUIDES = DigestGuides(releases="principle: r", articles="principle: a", topics=("テスト・品質", "その他"))


class ArticleSummarizer:
    model = "fake"

    def __init__(self):
        self.calls = []

    def summarize(self, title, url, text, kind=""):
        self.calls.append((title, kind))
        level = "skip" if "お知らせ" in title else "pick"
        digest = {"topic": "テスト・品質", "level": level, "about": "負荷試験の進め方", "digest_summary": "目標を先に決める。", "priority_reason": "具体的"}
        return RawSummary(title_ja=title, summary_ja="要約", key_points=[], category="解説・考察", digest=digest)


def test_trending_feed_filters_and_writes_digest_fields(tmp_path, taxonomy):
    skip_list = SkipList(tmp_path / "state/skipped.json")
    summarizer = ArticleSummarizer()
    result = do_run(tmp_path, FakeFetcher(HATENA_RDF.encode()), summarizer, taxonomy, feed=TREND, guides=GUIDES, skip_list=skip_list)
    # 報道サイトとブックマークの少ないスライドは要約に回さない。キーワードに合うものは回す
    assert [c[0] for c in summarizer.calls] == ["負荷試験のやり方", "情報漏えいのお知らせ", "Copilot の話（ブックマークは少ない）"]
    assert {c[1] for c in summarizer.calls} == {"articles"}
    # 技術記事ではないと判定されたものは保存せず、次回は判定もしない
    assert result.not_articles == 1 and len(result.written) == 2
    fm = next(f for f in map(front_matter, result.written) if f["title"] == "負荷試験のやり方")
    assert fm["source_url"] == "https://tech.example.co.jp/entry/load-test"  # 追跡用のクエリは落とす
    assert fm["digest"] == "articles" and fm["level"] == "pick" and fm["topic"] == "テスト・品質"
    assert fm["site_name"] == "tech.example.co.jp" and fm["reactions"] == "ブックマーク 86"
    assert fm["sources"] == ["はてなブックマーク IT"]
    # 公開日が古くても、話題になっていれば取り込む
    assert fm["date"].year == 2026 and fm["date"].month == 6

    second = ArticleSummarizer()
    again = do_run(tmp_path, FakeFetcher(HATENA_RDF.encode()), second, taxonomy, feed=TREND, guides=GUIDES, skip_list=skip_list)
    assert second.calls == [] and again.written == []


OFFICIAL_RSS = """<?xml version="1.0"?><rss version="2.0"><channel><title>t</title>
<item><title>製品のお知らせ</title><link>https://blog.example.com/news</link><description>%s</description>
<pubDate>Sun, 29 Nov 2026 00:00:00 GMT</pubDate></item>
</channel></rss>""" % ("本文" * 300)


def test_own_site_feed_keeps_articles_judged_as_not_technical(tmp_path, taxonomy):
    # 公式ブログ（trending でないフィード）は、技術記事ではないと判定されても捨てず、一行だけにする
    official = Feed(id="official", name="Official Blog", url="https://blog.example.com/feed", digest="articles")
    skip_list = SkipList(tmp_path / "state/skipped.json")
    result = do_run(tmp_path, FakeFetcher(OFFICIAL_RSS.encode()), ArticleSummarizer(), taxonomy, feed=official, guides=GUIDES, skip_list=skip_list)
    assert result.not_articles == 0 and len(result.written) == 1 and not skip_list.ids()
    fm = front_matter(result.written[0])
    assert fm["digest"] == "articles" and fm["level"] == "brief" and fm["digest_summary"] == ""
    # 知らないホストでも、一覧にはフィード名で出す
    assert fm["site_name"] == "Official Blog" and fm["sources"] == ["Official Blog"]


class PagedFetcher(FakeFetcher):
    def __init__(self, pages):
        super().__init__(b"")
        self.pages = pages
        self.urls = []

    def fetch_feed(self, feed):
        self.urls.append(feed.url)
        page = self.pages.get(feed.url)
        if page is None:
            raise httpx.HTTPError("404")
        return parse_feed(feed, page)


def _rss(*items):
    body = "".join(
        f"<item><title>{t}</title><link>https://example.com/{t}</link><pubDate>{d}</pubDate>"
        f"<category>Improvement</category><category>Copilot</category><description>{'x' * 600}</description></item>"
        for t, d in items
    )
    return f'<?xml version="1.0"?><rss version="2.0"><channel><title>c</title>{body}</channel></rss>'.encode()


def test_paged_feed_goes_back_until_it_meets_old_or_known_entries(tmp_path, taxonomy):
    feed = Feed(id="changelog", name="Changelog", url="https://example.com/feed", digest="releases", lookback_days=20, max_pages=5)
    pages = {
        "https://example.com/feed": _rss(("a", "Mon, 30 Nov 2026 01:00:00 GMT"), ("b", "Sun, 29 Nov 2026 01:00:00 GMT")),
        "https://example.com/feed?paged=2": _rss(("c", "Fri, 20 Nov 2026 01:00:00 GMT"), ("old", "Sun, 01 Nov 2026 01:00:00 GMT")),
        "https://example.com/feed?paged=3": _rss(("older", "Thu, 01 Oct 2026 01:00:00 GMT")),
    }
    fetcher = PagedFetcher(pages)
    result = do_run(tmp_path, fetcher, DummySummarizer(taxonomy, GUIDES), taxonomy, feed=feed, guides=GUIDES)
    assert fetcher.urls == ["https://example.com/feed", "https://example.com/feed?paged=2"]
    assert len(result.written) == 3
    fm = front_matter(result.written[0])
    assert fm["digest"] == "releases" and fm["priority"] == "mid"
    assert fm["products"] == ["Copilot"]  # 種別のカテゴリは製品名から除く

    # 2 回目は 1 ページ目がすべて保存済みなので、先のページは見に行かない
    fetcher.urls.clear()
    do_run(tmp_path, fetcher, DummySummarizer(taxonomy, GUIDES), taxonomy, feed=feed, guides=GUIDES)
    assert fetcher.urls == ["https://example.com/feed"]


class RejudgeFetcher(FakeFetcher):
    def __init__(self, texts):
        super().__init__(b"")
        self.texts = texts

    def fetch_article_text(self, url):
        return self.texts.get(url, "")


class StricterSummarizer:
    model = "fake-2"

    def summarize(self, title, url, text, kind=""):
        digest = {"digest_title": f"新: {title}", "status": "モデル", "priority": "high", "digest_summary": "x",
                  "deadline": "", "availability": "", "priority_reason": "r"}
        return RawSummary(title_ja=title, summary_ja="新しい要約", key_points=[], category="新機能・アップデート", digest=digest)


def test_rejudge_rewrites_saved_articles_in_place(tmp_path, taxonomy):
    feed = Feed(id="changelog", name="Changelog", url="https://example.com/feed", digest="releases")
    pages = {"https://example.com/feed": _rss(("a", "Mon, 30 Nov 2026 01:00:00 GMT"), ("b", "Sun, 29 Nov 2026 01:00:00 GMT"))}
    first = do_run(tmp_path, PagedFetcher(pages), DummySummarizer(taxonomy, GUIDES), taxonomy, feed=feed, guides=GUIDES)
    before = {p: front_matter(p) for p in first.written}

    fetcher = RejudgeFetcher({"https://example.com/a": "本文" * 200})  # b は取り直せない
    result = rejudge(
        kinds={"releases"}, feeds_config=FeedsConfig(settings=Settings(), feeds=[feed]), taxonomy=taxonomy,
        fetcher=fetcher, summarizer=StricterSummarizer(), out_dir=tmp_path / "articles", guides=GUIDES, now=NOW,
    )
    assert len(result.written) == 1 and result.failed == 1
    path = result.written[0]
    after = front_matter(path)
    assert after["original_title"] == "a" and after["digest_title"] == "新: a" and after["model"] == "fake-2"
    # AI モデルの記事は、返ってきた値にかかわらず低・要約なし
    assert (after["priority"], after["digest_summary"]) == ("low", "")
    # 入った日・公開日・製品名は変えない
    assert (after["collected_at"], after["date"], after["products"]) == (before[path]["collected_at"], before[path]["date"], ["Copilot"])
    other = next(p for p in first.written if p != path)
    assert front_matter(other) == before[other]
