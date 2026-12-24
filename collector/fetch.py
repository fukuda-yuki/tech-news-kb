"""フィードと記事ページの取得。

User-Agent を明示し、同じホストへの連続アクセスは間隔を空け、タイムアウトを設定する。
取得した本文はメモリ上でのみ使い、保存しない。
"""

from __future__ import annotations

import calendar
import logging
import re
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from urllib.parse import urlsplit

import feedparser
import httpx
import lxml.html
import trafilatura

from .config import Feed
from .urls import strip_tracking

log = logging.getLogger(__name__)

USER_AGENT = "tech-news-kb-collector/0.1 (+RSS reader; personal knowledge base)"
TIMEOUT_SECONDS = 20.0
HOST_INTERVAL_SECONDS = 1.0
SHORT_TEXT_THRESHOLD = 500


@dataclass
class FeedEntry:
    feed: Feed
    title: str
    link: str
    published: datetime | None  # UTC。フィードに日時がなければ None
    text: str  # HTML を除いたフィード上の本文・概要
    tags: list[str] = field(default_factory=list)  # フィードに付いているカテゴリ名
    bookmarks: int | None = None  # はてなブックマークのフィードにある件数


class Fetcher:
    """ホストごとにアクセス間隔を空ける HTTP クライアント。"""

    def __init__(
        self,
        user_agent: str = USER_AGENT,
        timeout: float = TIMEOUT_SECONDS,
        host_interval: float = HOST_INTERVAL_SECONDS,
    ) -> None:
        self._client = httpx.Client(
            headers={"User-Agent": user_agent},
            timeout=timeout,
            follow_redirects=True,
        )
        self._host_interval = host_interval
        self._last_access: dict[str, float] = {}

    def close(self) -> None:
        self._client.close()

    def get(self, url: str) -> httpx.Response:
        host = urlsplit(url).netloc.lower()
        last = self._last_access.get(host)
        if last is not None:
            wait = self._host_interval - (time.monotonic() - last)
            if wait > 0:
                time.sleep(wait)
        try:
            response = self._client.get(url)
        finally:
            self._last_access[host] = time.monotonic()
        response.raise_for_status()
        return response

    def get_json(self, url: str):
        return self.get(url).json()

    def fetch_feed(self, feed: Feed) -> list[FeedEntry]:
        response = self.get(feed.url)
        return parse_feed(feed, response.content)

    def fetch_article_text(self, url: str) -> str:
        """記事ページを取得して本文を抽出する。失敗したら空文字。"""
        try:
            response = self.get(url)
        except httpx.HTTPError as e:
            log.warning("記事ページを取得できませんでした: %s (%s)", url, e)
            return ""
        text = trafilatura.extract(response.text, url=url, include_comments=False)
        return _collapse(text or "")


def parse_feed(feed: Feed, content: bytes) -> list[FeedEntry]:
    parsed = feedparser.parse(content)
    if parsed.bozo and not parsed.entries:
        raise ValueError(f"フィードを解析できませんでした: {parsed.bozo_exception}")
    entries: list[FeedEntry] = []
    for e in parsed.entries:
        link = e.get("link")
        if not link:
            continue
        entries.append(
            FeedEntry(
                feed=feed,
                title=_collapse(e.get("title", "")),
                link=strip_tracking(link),
                published=_entry_datetime(e),
                text=_entry_text(e),
                tags=[t for t in (_collapse(tag.get("term") or "") for tag in e.get("tags") or []) if t],
                bookmarks=_bookmarks(e),
            )
        )
    return entries


def _entry_datetime(entry) -> datetime | None:
    for key in ("published_parsed", "updated_parsed"):
        value = entry.get(key)
        if value:
            return datetime.fromtimestamp(calendar.timegm(value), tz=timezone.utc)
    return None


def _bookmarks(entry) -> int | None:
    value = entry.get("hatena_bookmarkcount")
    try:
        return int(value) if value is not None else None
    except (TypeError, ValueError):
        return None


def _entry_text(entry) -> str:
    candidates: list[str] = []
    for c in entry.get("content") or []:
        candidates.append(c.get("value", ""))
    candidates.append(entry.get("summary", ""))
    texts = [html_to_text(c) for c in candidates if c]
    return max(texts, key=len, default="")


def html_to_text(html: str) -> str:
    if not html.strip():
        return ""
    try:
        return _collapse(lxml.html.fromstring(html).text_content())
    except (lxml.etree.ParserError, ValueError):
        return _collapse(html)


def _collapse(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()
