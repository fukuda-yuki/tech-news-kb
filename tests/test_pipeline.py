from datetime import datetime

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
