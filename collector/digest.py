"""Discussion の本文を記事の Markdown から組み立てる。

正本は content/articles/ の Markdown で、Discussion は毎回そこから作り直す。
- リリースノート: 公開月ごとに 1 つ。週ごとに区切り、週の中は 高 → 中 → 低、それぞれ新しい順
- 技術記事: 入った週ごとに 1 つ。話題ごとに区切り、話題の中は新しい順

実行: python -m collector.digest [--dry-run]
"""

from __future__ import annotations

import argparse
import logging
import os
import sys
from collections import Counter
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path

import yaml

from . import JST
from .config import FALLBACK_TOPIC, load_digest_guides

log = logging.getLogger("collector.digest")

# GitHub の上限は 65,536 文字。余裕を持たせる
BODY_LIMIT = 60_000
SHRINK_STEP = 10
DRY_RUN_OUT = Path("build/digest")
DEFAULT_CATEGORY = "Announcements"

PRIORITY_NAMES = [("high", "🔴 高"), ("mid", "🟡 中"), ("low", "⚪ 低")]
_PRIORITY_ORDER = {"high": 0, "mid": 1, "low": 2}


@dataclass
class Entry:
    id: str
    title: str
    url: str
    published: date  # 公開日（JST）
    collected: date  # この一覧に入った日（JST）
    meta: dict

    def get(self, key: str) -> str:
        return str(self.meta.get(key) or "").strip()


@dataclass
class Digest:
    key: str  # 目印に使う（例: releases:2026-12）
    title: str
    body: str
    count: int

    @property
    def marker(self) -> str:
        return f"<!-- tech-news-kb:{self.key} -->"


def load_entries(articles_dir: Path) -> list[Entry]:
    entries: list[Entry] = []
    if not articles_dir.exists():
        return entries
    for path in sorted(articles_dir.rglob("*.md")):
        if path.name.startswith("_"):
            continue
        meta = _front_matter(path)
        if not meta or not meta.get("digest") or not meta.get("source_url"):
            continue
        published = _as_date(meta.get("date"))
        collected = _as_date(meta.get("collected_at")) or published
        if published is None or collected is None:
            continue
        entries.append(
            Entry(
                id=path.stem,
                title=str(meta.get("digest_title") or meta.get("title") or "").strip(),
                url=str(meta["source_url"]),
                published=published,
                collected=collected,
                meta=meta,
            )
        )
    return entries


def _front_matter(path: Path) -> dict | None:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end < 0:
        return None
    try:
        data = yaml.safe_load(text[4:end])
    except yaml.YAMLError as e:
        log.warning("front matter を読めません: %s (%s)", path, e)
        return None
    return data if isinstance(data, dict) else None


def _as_date(value) -> date | None:
    if isinstance(value, datetime):
        return value.astimezone(JST).date() if value.tzinfo else value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return _as_date(datetime.fromisoformat(value))
        except ValueError:
            return None
    return None


def md(d: date) -> str:
    return f"{d.month}/{d.day}"


def _text(value: str) -> str:
    # 一覧の 1 行に収めるため、改行と表の区切りをつぶす
    return " ".join(value.split()).replace("|", "｜")


def _link(title: str, url: str) -> str:
    label = _text(title).replace("[", "［").replace("]", "］") or url
    return f"[{label}]({url.replace(' ', '%20').replace('(', '%28').replace(')', '%29')})"


def monday(d: date) -> date:
    return d - timedelta(days=d.weekday())


def _fit(render, shrink_order: list[str]) -> str:
    """上限に収まるまで、shrink_order の順に要約を省いていく。それでも収まらなければ末尾を切る。"""
    short: set[str] = set()
    body = render(short)
    pos = 0
    while len(body) > BODY_LIMIT and pos < len(shrink_order):
        short.update(shrink_order[pos : pos + SHRINK_STEP])
        pos += SHRINK_STEP
        body = render(short)
    if len(body) > BODY_LIMIT:
        note = "\n\n（長すぎるため、ここから先は省略した。全件はサイトで見られる）\n"
        body = body[: BODY_LIMIT - len(note)].rsplit("\n", 1)[0] + note
    return body


# ---- リリースノート ---------------------------------------------------------


def build_releases(entries: list[Entry], year: int, month: int) -> Digest | None:
    rows = [e for e in entries if e.get("digest") == "releases" and (e.published.year, e.published.month) == (year, month)]
    if not rows:
        return None
    rows.sort(key=lambda e: (e.published, e.id), reverse=True)
    # 省く順: 低 → 中 → 高、それぞれ古いものから
    order = [e.id for e in sorted(rows, key=lambda e: (-_PRIORITY_ORDER.get(e.get("priority"), 1), e.published))]
    digest = Digest(key=f"releases:{year}-{month:02d}", title=f"リリースノート {year}.{month:02d}", body="", count=len(rows))

    def render(short: set[str]) -> str:
        cnt = Counter(e.get("priority") for e in rows)
        lines = [
            digest.marker,
            f"- 対象: {year} 年 {month} 月に公開された {len(rows)} 件（高 {cnt['high']} ／ 中 {cnt['mid']} ／ 低 {cnt['low']}）",
            "- 新しい週が上。週の中は 高 → 中 → 低、それぞれ新しい順",
            "- 日付は記事の公開日（日本時間）。`期日` は変更の実施日や対応の期限",
        ]
        if short:
            lines.append(f"- 長くなったため、{len(short)} 件は要約を省いた（要約はサイトで読める）")
        lines.append("")
        weeks: dict[date, list[Entry]] = {}
        for e in rows:
            weeks.setdefault(monday(e.published), []).append(e)
        for start in sorted(weeks, reverse=True):
            part = weeks[start]
            c = Counter(e.get("priority") for e in part)
            first, last = min(e.published for e in part), max(e.published for e in part)
            span = md(first) if first == last else f"{md(first)} 〜 {md(last)}"
            lines += [f"## {span}（{len(part)} 件：高 {c['high']}・中 {c['mid']}・低 {c['low']}）", ""]
            for key, name in PRIORITY_NAMES:
                group = [e for e in part if e.get("priority") == key]
                if not group:
                    continue
                lines += [f"### {name}", ""]
                lines += [_release_line(e, e.id in short) for e in group]
                lines.append("")
        return "\n".join(lines)

    digest.body = _fit(render, order)
    return digest


def _release_line(e: Entry, short: bool) -> str:
    products = e.meta.get("products") or []
    product = str(products[0]) if isinstance(products, list) and products else ""
    tags = " ".join(f"`{_text(t)}`" for t in (e.get("status"), product) if t)
    line = f"- **{md(e.published)}** {_link(e.title, e.url)} {tags}".rstrip()
    if e.get("deadline"):
        line += f" ／ 期日 **{e.get('deadline')}**"
    extra = []
    if not short and e.get("digest_summary"):
        extra.append(_text(e.get("digest_summary")))
    if e.get("availability"):
        extra.append(f"利用条件: {_text(e.get('availability'))}")
    if extra:
        line += "\n  <br>" + "<br>".join(extra)
    return line


# ---- 技術記事 ---------------------------------------------------------------


def build_articles(entries: list[Entry], week_start: date, topics: tuple[str, ...]) -> Digest | None:
    week_end = week_start + timedelta(days=6)
    rows = [
        e
        for e in entries
        if e.get("digest") == "articles" and e.get("level") != "skip" and week_start <= e.collected <= week_end
    ]
    if not rows:
        return None
    names = list(topics) or [FALLBACK_TOPIC]

    def topic_of(e: Entry) -> str:
        return e.get("topic") if e.get("topic") in names else names[-1]

    def newest_first(e: Entry):
        # 新しい日が上。同じ日の中は ⭐ が先、あとは反応の多い順
        return (-e.collected.toordinal(), e.get("level") != "pick", -_reaction_count(e), -e.published.toordinal(), e.id)

    rows.sort(key=newest_first)
    # 省く順: 要約つき → おすすめ、それぞれ古いものから
    order = [
        e.id
        for e in sorted(
            (e for e in rows if e.get("level") != "brief"),
            key=lambda e: (e.get("level") == "pick", e.collected, e.published),
        )
    ]
    title = f"技術記事 {week_start.year}.{week_start.month:02d}.{week_start.day:02d} 〜 {week_end.month:02d}.{week_end.day:02d}"
    digest = Digest(key=f"articles:{week_start.isoformat()}", title=title, body="", count=len(rows))

    def render(short: set[str]) -> str:
        def is_brief(e: Entry) -> bool:
            return e.get("level") == "brief" or e.id in short or not e.get("digest_summary")

        full = [e for e in rows if not is_brief(e)]
        brief = [e for e in rows if is_brief(e)]
        picks = sum(1 for e in full if e.get("level") == "pick")
        lines = [
            digest.marker,
            f"- 対象: {md(week_start)} 〜 {md(week_end)} に入った {len(rows)} 件"
            f"（⭐ おすすめ {picks} ／ 要約つき {len(full) - picks} ／ 一行だけ {len(brief)}）",
            "- 話題ごとに分けてある。話題の中は新しい順（同じ日の中は ⭐ が先）",
            "- 日付は、この一覧に入った日",
        ]
        if short:
            lines.append(f"- 長くなったため、{len(short)} 件は一行だけにした（要約はサイトで読める）")
        lines.append("")
        for name in names:
            part = [e for e in full if topic_of(e) == name]
            if not part:
                continue
            lines += [f"## {name}（{len(part)} 件）", ""]
            for e in part:
                star = "⭐ " if e.get("level") == "pick" else ""
                lines.append(f"- **{md(e.collected)}** {star}**{_link(e.title, e.url)}** {_article_meta(e)}".rstrip())
                lines.append(f"  <br>**何の話**: {_text(e.get('about'))}<br>{_text(e.get('digest_summary'))}")
            lines.append("")
        if brief:
            lines += [
                f"## 一行だけ（{len(brief)} 件）",
                "",
                "中身が一般論にとどまるもの、告知や日記、技術と関係の薄い読み物。",
                "",
            ]
            for e in brief:
                site = f"`{_text(e.get('site_name'))}` " if e.get("site_name") else ""
                about = f" — {_text(e.get('about'))}" if e.get("about") else ""
                lines.append(f"- **{md(e.collected)}** {_link(e.title, e.url)} {site}`{topic_of(e)}`{about}")
            lines.append("")
        return "\n".join(lines)

    digest.body = _fit(render, order)
    return digest


def _article_meta(e: Entry) -> str:
    parts = []
    if e.get("site_name"):
        parts.append(f"`{_text(e.get('site_name'))}`")
    if e.get("reactions"):
        parts.append(_text(e.get("reactions")))
    # 古い記事があとから話題になったときは、公開日も添える
    if (e.collected - e.published).days > 7:
        parts.append(f"（公開 {e.published.year}/{md(e.published)}）" if e.published.year != e.collected.year else f"（公開 {md(e.published)}）")
    return " ".join(parts)


def _reaction_count(e: Entry) -> int:
    digits = "".join(ch if ch.isdigit() else " " for ch in e.get("reactions")).split()
    return max((int(d) for d in digits), default=0)


# ---- どの Discussion を作り直すか ------------------------------------------


def build_all(entries: list[Entry], today: date, topics: tuple[str, ...]) -> list[Digest]:
    """今月（月初 3 日までは先月も）のリリースノートと、今週・先週の技術記事。"""
    months = [(today.year, today.month)]
    if today.day <= 3:
        prev = today.replace(day=1) - timedelta(days=1)
        months.append((prev.year, prev.month))
    this_week = monday(today)
    digests = [build_releases(entries, y, m) for y, m in months]
    digests += [build_articles(entries, w, topics) for w in (this_week, this_week - timedelta(days=7))]
    return [d for d in digests if d is not None]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="python -m collector.digest", description="記事の Markdown から Discussion を作り直す")
    p.add_argument("--dry-run", action="store_true", help=f"GitHub には送らず、本文を {DRY_RUN_OUT} に書き出す")
    p.add_argument("--articles", type=Path, default=Path("content/articles"), help="記事の Markdown の場所")
    p.add_argument("--root", type=Path, default=Path("."), help="リポジトリのルート")
    args = p.parse_args(argv)
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)

    root: Path = args.root
    guides = load_digest_guides(root)
    digests = build_all(load_entries(root / args.articles), datetime.now(JST).date(), guides.topics)
    if not digests:
        log.info("Discussion に載せる記事がありません")
        return 0

    if args.dry_run:
        out = root / DRY_RUN_OUT
        out.mkdir(parents=True, exist_ok=True)
        for d in digests:
            path = out / f"{d.key.replace(':', '-')}.md"
            path.write_text(f"# {d.title}\n\n{d.body}", encoding="utf-8", newline="\n")
            log.info("%s: %d 件 / %d 文字 → %s", d.title, d.count, len(d.body), path)
        return 0

    from .discussions import DiscussionsClient, DiscussionsError

    token = os.environ.get("GITHUB_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY")
    if not token or not repo:
        log.error("GITHUB_TOKEN と GITHUB_REPOSITORY が必要です。試すだけなら --dry-run を使う")
        return 2
    failed = 0
    with DiscussionsClient(token, repo, os.environ.get("DISCUSSION_CATEGORY") or DEFAULT_CATEGORY) as client:
        for d in digests:
            try:
                action, url = client.upsert(d.title, d.marker, d.body)
            except DiscussionsError as e:
                failed += 1
                log.error("%s を更新できませんでした: %s", d.title, e)
                continue
            log.info("%s: %s（%d 件 / %d 文字） %s", d.title, action, d.count, len(d.body), url)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
