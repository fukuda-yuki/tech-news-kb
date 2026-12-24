"""収集の本体：フィード取得 → 重複除外 → 要約・分類 → Markdown 出力。"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field, replace
from datetime import datetime, timedelta
from pathlib import Path
from typing import Protocol

import httpx

from . import JST
from .classify import classify, clean_digest
from .config import DigestGuides, Feed, FeedsConfig, Taxonomy
from .fetch import SHORT_TEXT_THRESHOLD, FeedEntry
from .sites import enrich
from .state import FeedState, SkipList, TagCandidates
from .summarize import FatalSummaryError, RawSummary, SummaryError
from .urls import article_id, host_of
from .writer import Article, existing_ids, write

log = logging.getLogger(__name__)

# 連続してこの回数 LLM 呼び出しに失敗したら、その回の呼び出しを打ち切る
MAX_CONSECUTIVE_FAILURES = 3


class Summarizer(Protocol):
    model: str

    def summarize(self, title: str, url: str, text: str) -> RawSummary: ...


class FetcherLike(Protocol):
    def fetch_feed(self, feed) -> list[FeedEntry]: ...

    def fetch_article_text(self, url: str) -> str: ...


@dataclass
class RunResult:
    written: list[Path] = field(default_factory=list)
    skipped_existing: int = 0
    failed: int = 0
    deferred: int = 0
    not_articles: int = 0  # 技術記事ではないと判定して保存しなかった件数
    aborted: bool = False
    feed_errors: list[str] = field(default_factory=list)


def run(
    *,
    feeds_config: FeedsConfig,
    taxonomy: Taxonomy,
    fetcher: FetcherLike,
    summarizer: Summarizer,
    out_dir: Path,
    feed_state: FeedState,
    tag_candidates: TagCandidates,
    now: datetime | None = None,
    max_items: int | None = None,
    feed_ids: list[str] | None = None,
    guides: DigestGuides | None = None,
    skip_list: SkipList | None = None,
) -> RunResult:
    now = now or datetime.now(JST)
    limit = feeds_config.settings.max_items_per_run if max_items is None else max_items
    guides = guides or DigestGuides()
    result = RunResult()
    known = existing_ids(out_dir)
    if skip_list is not None:
        known |= skip_list.ids()

    # 1. フィードを取得し、取り込み期間内で未保存の記事を集める
    pending: list[tuple[str, FeedEntry]] = []
    for feed in feeds_config.feeds:
        if not feed.enabled or (feed_ids and feed.id not in feed_ids):
            continue
        since = feed_state.since(feed.id, now, feed.lookback_days or feeds_config.settings.lookback_days)
        total = 0
        for page in range(1, feed.max_pages + 1):
            try:
                entries = fetcher.fetch_feed(feed if page == 1 else replace(feed, url=_paged(feed.url, page)))
            except (httpx.HTTPError, ValueError) as e:
                if page == 1:
                    log.error("フィードを取得できませんでした: %s (%s)", feed.id, e)
                    result.feed_errors.append(feed.id)
                break
            total += len(entries)
            fresh = 0
            for entry in entries:
                if not _wanted(feed, entry, since, now):
                    continue
                aid = article_id(entry.link)
                if aid in known:
                    result.skipped_existing += 1
                    continue
                known.add(aid)  # 同じ実行内の重複（複数フィードに同じ記事）も除く
                pending.append((aid, entry))
                fresh += 1
            # 次のページへ進むのは、このページがすべて未保存の記事だったときだけ
            if not entries or fresh < len(entries):
                break
        log.info("%s: %d 件取得", feed.id, total)

    # 古い順に処理する。フィードから先に消えるのは古い記事のため
    pending.sort(key=lambda p: p[1].published or now)
    if len(pending) > limit:
        result.deferred = len(pending) - limit
        log.info("上限 %d 件を超えた %d 件は次回に回します", limit, result.deferred)
        pending = pending[:limit]

    # 2. 要約・分類して書き出す
    consecutive_failures = 0
    for aid, entry in pending:
        kind = entry.feed.digest
        title = entry.title
        text = entry.text
        info = None
        if kind == "articles":
            info = enrich(fetcher, entry)
            title, text = info.title or title, info.text
        elif len(text) < SHORT_TEXT_THRESHOLD:
            page_text = fetcher.fetch_article_text(entry.link)
            if len(page_text) > len(text):
                text = page_text
        try:
            if kind:
                raw = summarizer.summarize(title, entry.link, text, kind=kind)
            else:
                raw = summarizer.summarize(title, entry.link, text)
        except FatalSummaryError as e:
            log.error("LLM 呼び出しを打ち切ります: %s", e)
            result.aborted = True
            break
        except SummaryError as e:
            result.failed += 1
            consecutive_failures += 1
            log.warning("要約に失敗したのでスキップします（次回再試行）: %s (%s)", entry.link, e)
            if consecutive_failures >= MAX_CONSECUTIVE_FAILURES:
                log.error("%d 回続けて失敗したため、LLM 呼び出しを打ち切ります", consecutive_failures)
                result.aborted = True
                break
            continue
        consecutive_failures = 0

        digest = clean_digest(kind, raw.digest, guides.topics) if kind else {}
        if digest.get("level") == "skip":
            # 報道やお知らせなど。保存せず、次回以降も判定し直さない
            result.not_articles += 1
            if skip_list is not None:
                skip_list.add(aid, now)
            log.info("技術記事ではないため保存しません: %s", entry.link)
            continue

        classified = classify(raw, taxonomy, context=f"({entry.link})")
        tag_candidates.add(classified.candidates, now)
        extra: dict[str, object] = {}
        source_name = entry.feed.name
        if kind:
            extra["digest"] = kind
            extra.update(digest)
        if kind == "releases":
            extra["products"] = [t for t in entry.tags if t not in _RELEASE_TYPE_TAGS]
        if info is not None:
            extra["site_name"] = info.site
            extra["reactions"] = info.reactions
            if info.known_site:
                source_name = info.site
        article = Article(
            id=aid,
            title=raw.title_ja or title,
            original_title=title,
            source_url=entry.link,
            feed_id=entry.feed.id,
            source_name=source_name,
            date=(info.published if info is not None and info.published else None) or entry.published or now,
            collected_at=now,
            categories=classified.categories,
            technologies=classified.technologies,
            summary=raw.summary_ja,
            key_points=classified.key_points,
            model=summarizer.model,
            extra=extra,
        )
        result.written.append(write(out_dir, article))

    return result


# GitHub Changelog のカテゴリのうち、製品名ではなく種別を表すもの
_RELEASE_TYPE_TAGS = {"Release", "Improvement", "Retired"}


def _paged(url: str, page: int) -> str:
    return f"{url}{'&' if '?' in url else '?'}paged={page}"


def _wanted(feed: Feed, entry: FeedEntry, since: datetime, now: datetime) -> bool:
    """フィードの設定に照らして、この記事を取り込むか。"""
    if entry.published is not None:
        if not feed.trending and entry.published < since:
            return False
        if feed.max_age_days and entry.published < now - timedelta(days=feed.max_age_days):
            return False
    host = host_of(entry.link)
    if any(host == h or host.endswith("." + h) for h in feed.exclude_hosts):
        return False
    if any(part in entry.link for part in feed.exclude_urls):
        return False
    if feed.min_bookmarks and (entry.bookmarks or 0) < feed.min_bookmarks:
        title = entry.title.lower()
        if not any(k.lower() in title for k in feed.keywords):
            return False
    return True
