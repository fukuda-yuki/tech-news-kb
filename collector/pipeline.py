"""収集の本体：フィード取得 → 重複除外 → 要約・分類 → Markdown 出力。"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Protocol

import httpx

from . import JST
from .classify import classify
from .config import FeedsConfig, Taxonomy
from .fetch import SHORT_TEXT_THRESHOLD, FeedEntry
from .state import FeedState, TagCandidates
from .summarize import FatalSummaryError, RawSummary, SummaryError
from .urls import article_id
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
) -> RunResult:
    now = now or datetime.now(JST)
    limit = feeds_config.settings.max_items_per_run if max_items is None else max_items
    result = RunResult()
    known = existing_ids(out_dir)

    # 1. フィードを取得し、取り込み期間内で未保存の記事を集める
    pending: list[tuple[str, FeedEntry]] = []
    for feed in feeds_config.feeds:
        if not feed.enabled or (feed_ids and feed.id not in feed_ids):
            continue
        try:
            entries = fetcher.fetch_feed(feed)
        except (httpx.HTTPError, ValueError) as e:
            log.error("フィードを取得できませんでした: %s (%s)", feed.id, e)
            result.feed_errors.append(feed.id)
            continue
        since = feed_state.since(feed.id, now, feeds_config.settings.lookback_days)
        for entry in entries:
            if entry.published is not None and entry.published < since:
                continue
            aid = article_id(entry.link)
            if aid in known:
                result.skipped_existing += 1
                continue
            known.add(aid)  # 同じ実行内の重複（複数フィードに同じ記事）も除く
            pending.append((aid, entry))
        log.info("%s: %d 件取得", feed.id, len(entries))

    # 古い順に処理する。フィードから先に消えるのは古い記事のため
    pending.sort(key=lambda p: p[1].published or now)
    if len(pending) > limit:
        result.deferred = len(pending) - limit
        log.info("上限 %d 件を超えた %d 件は次回に回します", limit, result.deferred)
        pending = pending[:limit]

    # 2. 要約・分類して書き出す
    consecutive_failures = 0
    for aid, entry in pending:
        text = entry.text
        if len(text) < SHORT_TEXT_THRESHOLD:
            page_text = fetcher.fetch_article_text(entry.link)
            if len(page_text) > len(text):
                text = page_text
        try:
            raw = summarizer.summarize(entry.title, entry.link, text)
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

        classified = classify(raw, taxonomy, context=f"({entry.link})")
        tag_candidates.add(classified.candidates, now)
        article = Article(
            id=aid,
            title=raw.title_ja or entry.title,
            original_title=entry.title,
            source_url=entry.link,
            feed_id=entry.feed.id,
            source_name=entry.feed.name,
            date=entry.published or now,
            collected_at=now,
            categories=classified.categories,
            technologies=classified.technologies,
            summary=raw.summary_ja,
            key_points=classified.key_points,
            model=summarizer.model,
        )
        result.written.append(write(out_dir, article))

    return result
