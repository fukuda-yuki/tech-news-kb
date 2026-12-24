"""サイトごとの本文・反応数の取得（技術記事用）。

Qiita と Zenn は API から本文と「いいね」の数を取り、それ以外は記事ページから本文を抜き出す。
取得した本文はメモリ上でのみ使い、保存しない。
"""

from __future__ import annotations

import logging
import re
from dataclasses import dataclass
from datetime import datetime

import httpx
import lxml.html
import trafilatura

from .fetch import FeedEntry, html_to_text
from .urls import host_of

log = logging.getLogger(__name__)

# 要約に渡す本文の長さ（先頭と末尾を残し、間を省く）
HEAD_CHARS = 5000
TAIL_CHARS = 1500
SHORT_TEXT_THRESHOLD = 500
CODE_MARK = "［コード］"
OMIT_MARK = "\n［…中略…］\n"

_SITE_NAMES = {
    "qiita.com": "Qiita",
    "zenn.dev": "Zenn",
    "speakerdeck.com": "Speaker Deck",
    "www.docswell.com": "Docswell",
    "docswell.com": "Docswell",
    "note.com": "note",
}
_QIITA_RE = re.compile(r"^https://qiita\.com/[^/]+/items/([0-9a-f]+)")
_ZENN_RE = re.compile(r"^https://zenn\.dev/[^/]+/articles/([^/?#]+)")
_TITLE_SUFFIX_RE = re.compile(r"\s*(\| ドクセル|- Qiita|- Speaker Deck|｜note)\s*$")
_FENCE_RE = re.compile(r"```.*?```", re.S)
_PRE_RE = re.compile(r"(?is)<pre.*?</pre>")
_NOISE_RE = re.compile(r"(?is)<(script|style|nav|header|footer|aside|svg|form|noscript)\b.*?</\1>")
_MAIN_RE = re.compile(r"(?is)<(article|main)\b.*</\1>")


@dataclass
class Enriched:
    text: str
    title: str
    site: str  # 表示用のサイト名。知らないサイトはホスト名
    known_site: bool
    reactions: str  # 「いいね 42・ストック 1」のような表示用の文字列
    published: datetime | None = None


def site_name(url: str) -> tuple[str, bool]:
    host = host_of(url)
    if host in _SITE_NAMES:
        return _SITE_NAMES[host], True
    return (host[4:] if host.startswith("www.") else host), False


def clean_title(title: str) -> str:
    title = re.sub(r"[\x00-\x1f\x7f]+", " ", title)
    return _TITLE_SUFFIX_RE.sub("", title).strip()


def clip(text: str) -> str:
    if len(text) <= HEAD_CHARS + TAIL_CHARS:
        return text
    return text[:HEAD_CHARS] + OMIT_MARK + text[-TAIL_CHARS:]


def enrich(fetcher, entry: FeedEntry) -> Enriched:
    """記事の本文・タイトル・反応数をそろえる。取れないものは空のまま返す。"""
    site, known = site_name(entry.link)
    result = Enriched(text=entry.text, title=clean_title(entry.title), site=site, known_site=known, reactions="")
    parts: list[str] = []
    try:
        qiita = _QIITA_RE.match(entry.link)
        zenn = _ZENN_RE.match(entry.link)
        if qiita:
            data = fetcher.get_json(f"https://qiita.com/api/v2/items/{qiita.group(1)}")
            result.text = _FENCE_RE.sub(CODE_MARK, str(data.get("body") or ""))
            result.title = clean_title(str(data.get("title") or result.title))
            result.published = _parse_time(data.get("created_at"))
            parts.append(f"いいね {int(data.get('likes_count') or 0)}")
            parts.append(f"ストック {int(data.get('stocks_count') or 0)}")
        elif zenn:
            data = fetcher.get_json(f"https://zenn.dev/api/articles/{zenn.group(1)}").get("article") or {}
            result.text = html_to_text(_PRE_RE.sub(CODE_MARK, str(data.get("body_html") or "")))
            result.title = clean_title(str(data.get("title") or result.title))
            result.published = _parse_time(data.get("published_at"))
            parts.append(f"いいね {int(data.get('liked_count') or 0)}")
    except (httpx.HTTPError, ValueError, TypeError, AttributeError) as e:
        log.warning("API から本文を取れなかったので記事ページを使います: %s (%s)", entry.link, e)

    if len(result.text) < SHORT_TEXT_THRESHOLD:
        page_text, page_title = _page(fetcher, entry.link)
        if len(page_text) > len(result.text):
            result.text = page_text
        # フィードのタイトルが文字化けしているときは、記事ページのものを使う
        if page_title and ("\ufffd" in result.title or not result.title):
            result.title = clean_title(page_title)

    if entry.bookmarks:
        parts.append(f"ブックマーク {entry.bookmarks}")
    result.reactions = "・".join(parts)
    result.text = clip(result.text)
    return result


def _page(fetcher, url: str) -> tuple[str, str]:
    try:
        html = fetcher.get(url).text
    except httpx.HTTPError as e:
        log.warning("記事ページを取得できませんでした: %s (%s)", url, e)
        return "", ""
    title = ""
    try:
        node = lxml.html.fromstring(html).find(".//title")
        title = re.sub(r"\s+", " ", node.text_content()).strip() if node is not None else ""
    except (lxml.etree.ParserError, ValueError):
        pass
    text = re.sub(r"\s+", " ", trafilatura.extract(html, url=url, include_comments=False) or "").strip()
    if len(text) < SHORT_TEXT_THRESHOLD:
        # スライドの文字起こしなど、本文として認識されないページ向けの粗い抜き出し
        main = _MAIN_RE.search(html)
        loose = html_to_text(_NOISE_RE.sub(" ", main.group(0) if main else html))
        if len(loose) > len(text):
            text = loose
    return text, title


def _parse_time(value) -> datetime | None:
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo else None
