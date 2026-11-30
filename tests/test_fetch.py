from datetime import datetime, timezone

import httpx
import pytest

from collector.config import Feed
from collector.fetch import USER_AGENT, Fetcher, html_to_text, parse_feed

FEED = Feed(id="sample", name="Sample", url="https://example.com/feed")


def test_parse_feed_picks_longer_text_and_dates(sample_feed_xml):
    entries = parse_feed(FEED, sample_feed_xml)
    assert [e.title for e in entries] == ["Copilot agent mode in VS Code", ".NET 11 Preview 1", "Very old post"]
    first = entries[0]
    assert first.published == datetime(2026, 11, 29, 1, 0, tzinfo=timezone.utc)
    # 短い description ではなく content:encoded の本文を使い、HTML は除く
    assert first.text.startswith("GitHub Copilot now supports agent mode")
    assert "<p>" not in first.text


def test_parse_feed_handles_missing_link_and_date():
    xml = b"""<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom"><title>t</title>
      <entry><title>no link</title><updated>2026-11-30T00:00:00Z</updated></entry>
      <entry><title>updated only</title><link href="https://example.com/u"/><updated>2026-11-30T00:00:00Z</updated></entry>
      <entry><title>no date</title><link href="https://example.com/n"/></entry>
    </feed>"""
    entries = parse_feed(FEED, xml)
    assert [e.title for e in entries] == ["updated only", "no date"]
    assert entries[0].published == datetime(2026, 11, 30, tzinfo=timezone.utc)
    assert entries[1].published is None


def test_parse_feed_rejects_non_feed():
    with pytest.raises(ValueError):
        parse_feed(FEED, b"<html><body>not a feed")


def test_html_to_text_collapses_whitespace():
    assert html_to_text("<p>a\n  <b>b</b></p>\n<p>c</p>") == "a b c"
    assert html_to_text("   ") == ""


def make_fetcher(handler, **kw):
    fetcher = Fetcher(**kw)
    fetcher._client = httpx.Client(transport=httpx.MockTransport(handler), headers={"User-Agent": USER_AGENT})
    return fetcher


def test_fetcher_sends_user_agent_and_raises_on_http_error():
    seen = []

    def handler(request):
        seen.append(request.headers["User-Agent"])
        return httpx.Response(404 if request.url.path == "/missing" else 200, content=b"ok")

    fetcher = make_fetcher(handler, host_interval=0)
    assert fetcher.get("https://example.com/ok").content == b"ok"
    with pytest.raises(httpx.HTTPStatusError):
        fetcher.get("https://example.com/missing")
    assert seen == [USER_AGENT, USER_AGENT]


def test_fetcher_waits_between_requests_to_same_host(monkeypatch):
    sleeps = []
    monkeypatch.setattr("collector.fetch.time.sleep", sleeps.append)
    fetcher = make_fetcher(lambda r: httpx.Response(200), host_interval=5)
    fetcher.get("https://a.example/1")
    fetcher.get("https://b.example/1")  # 別ホストは待たない
    fetcher.get("https://a.example/2")
    assert len(sleeps) == 1 and 0 < sleeps[0] <= 5


def test_article_text_is_empty_when_page_fails():
    fetcher = make_fetcher(lambda r: httpx.Response(500), host_interval=0)
    assert fetcher.fetch_article_text("https://example.com/post") == ""
