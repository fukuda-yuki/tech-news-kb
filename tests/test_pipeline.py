from datetime import datetime

import httpx
import yaml

from collector import JST
from collector.config import FeedsConfig, Feed, Settings
from collector.fetch import parse_feed
from collector.pipeline import run
from collector.state import FeedState, TagCandidates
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
        feeds_config=FeedsConfig(settings=Settings(max_items_per_run=50, lookback_days=7), feeds=[FEED]),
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
