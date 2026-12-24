"""コマンドライン：python -m collector [--dry-run] ..."""

from __future__ import annotations

import argparse
import logging
import os
import sys
from datetime import datetime
from pathlib import Path

from . import JST

from .config import ConfigError, load_digest_guides, load_feeds, load_taxonomy
from .fetch import Fetcher
from .pipeline import rejudge, run
from .state import FeedState, SkipList, TagCandidates
from .summarize import ClaudeSummarizer, DummySummarizer

log = logging.getLogger("collector")

DEFAULT_OUT = Path("content/articles")
DRY_RUN_OUT = Path("build/dry-run/articles")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(prog="python -m collector", description="技術ニュースを集めて要約する")
    p.add_argument(
        "--dry-run",
        action="store_true",
        help=f"Claude API を呼ばずダミーの要約を入れる。出力先の既定は {DRY_RUN_OUT}、state/ は更新しない",
    )
    p.add_argument("--out", type=Path, help=f"Markdown の出力先（既定 {DEFAULT_OUT}）")
    p.add_argument("--limit", type=int, help="この回に要約する件数の上限（feeds.yml の設定を上書き）")
    p.add_argument("--feed", action="append", dest="feeds", help="対象のフィード id（複数指定可）")
    p.add_argument(
        "--rejudge",
        choices=["releases", "articles", "all"],
        help="新しい記事は集めず、保存済みの記事を今の基準で要約・判定し直す（config/priority*.yml を直したあとに使う）",
    )
    p.add_argument("--rejudge-days", type=int, default=31, help="判定し直す対象：直近この日数に取り込んだ記事（既定 31）")
    p.add_argument("--root", type=Path, default=Path("."), help="リポジトリのルート")
    p.add_argument("-v", "--verbose", action="store_true")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    # Windows でパイプに出すとロケールの文字コード（cp932）になり日本語が化けるため
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s %(name)s: %(message)s",
    )
    # httpx は要求ごとに INFO ログを出すので抑える
    logging.getLogger("httpx").setLevel(logging.WARNING)

    root: Path = args.root
    try:
        feeds_config = load_feeds(root / "config/feeds.yml")
        taxonomy = load_taxonomy(root / "config/taxonomy.yml")
        guides = load_digest_guides(root)
    except (ConfigError, OSError, ValueError) as e:
        log.error("設定を読み込めません: %s", e)
        return 2

    if not args.dry_run and not os.environ.get("ANTHROPIC_API_KEY"):
        log.error("ANTHROPIC_API_KEY が設定されていません（Actions では secret に登録する）。試すだけなら --dry-run を使う")
        return 2

    out_dir = root / (args.out or (DRY_RUN_OUT if args.dry_run else DEFAULT_OUT))
    feed_state = FeedState(root / "state/feeds.json")
    tag_candidates = TagCandidates(root / "state/tag-candidates.json")
    skip_list = SkipList(root / "state/skipped.json")
    summarizer = DummySummarizer(taxonomy, guides) if args.dry_run else ClaudeSummarizer(taxonomy, guides=guides)
    log.info("model=%s out=%s", summarizer.model, out_dir)

    fetcher = Fetcher()
    if args.rejudge:
        try:
            redone = rejudge(
                kinds={"releases", "articles"} if args.rejudge == "all" else {args.rejudge},
                feeds_config=feeds_config,
                taxonomy=taxonomy,
                fetcher=fetcher,
                summarizer=summarizer,
                out_dir=out_dir,
                guides=guides,
                skip_list=skip_list,
                days=args.rejudge_days,
            )
        finally:
            fetcher.close()
        if not args.dry_run:
            skip_list.save(datetime.now(JST))
        log.info(
            "判定し直し: 書き直し %d 件 / 元のまま %d 件 / 記事でないため削除 %d 件%s",
            len(redone.written),
            redone.failed,
            redone.not_articles,
            " / LLM 呼び出しを途中で打ち切り" if redone.aborted else "",
        )
        return 0

    try:
        result = run(
            feeds_config=feeds_config,
            taxonomy=taxonomy,
            fetcher=fetcher,
            summarizer=summarizer,
            out_dir=out_dir,
            feed_state=feed_state,
            tag_candidates=tag_candidates,
            max_items=args.limit,
            feed_ids=args.feeds,
            guides=guides,
            skip_list=skip_list,
        )
    finally:
        fetcher.close()

    if not args.dry_run:
        feed_state.save()
        tag_candidates.save()
        skip_list.save(datetime.now(JST))

    log.info(
        "完了: 新規 %d 件 / 既存スキップ %d 件 / 失敗 %d 件 / 次回へ %d 件 / 記事でないため除外 %d 件%s",
        len(result.written),
        result.skipped_existing,
        result.failed,
        result.deferred,
        result.not_articles,
        " / LLM 呼び出しを途中で打ち切り" if result.aborted else "",
    )
    if result.feed_errors:
        log.warning("取得できなかったフィード: %s", ", ".join(result.feed_errors))
    return 0
