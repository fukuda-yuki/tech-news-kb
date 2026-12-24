"""記事 Markdown（Hugo の front matter つき）の生成と書き出し。"""

from __future__ import annotations

import json

import yaml
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from . import JST


@dataclass
class Article:
    id: str
    title: str
    original_title: str
    source_url: str
    feed_id: str
    source_name: str
    date: datetime  # 記事の公開日時（tz 付き）
    collected_at: datetime  # tz 付き
    categories: list[str]
    technologies: list[str]
    summary: str
    key_points: list[str]
    model: str
    # Discussion 用の追加項目（priority、topic など）。値は文字列か文字列のリスト
    extra: dict[str, object] = field(default_factory=dict)


def _q(value) -> str:
    # JSON の文字列・配列は YAML としても正しく、エスケープの心配がない
    return json.dumps(value, ensure_ascii=False)


def _iso(dt: datetime) -> str:
    return dt.astimezone(JST).isoformat(timespec="seconds")


def _link_target(url: str) -> str:
    return url.replace(" ", "%20").replace("(", "%28").replace(")", "%29")


def render(article: Article) -> str:
    # Hugo では front matter の url が予約語なので、元記事は source_url に入れる
    lines = [
        "---",
        f"title: {_q(article.title)}",
        f"original_title: {_q(article.original_title)}",
        f"source_url: {_q(article.source_url)}",
        f"feed_id: {_q(article.feed_id)}",
        f"date: {_iso(article.date)}",
        f"collected_at: {_iso(article.collected_at)}",
        f"categories: {_q(article.categories)}",
        f"technologies: {_q(article.technologies)}",
        f"sources: {_q([article.source_name])}",
        f"model: {_q(article.model)}",
        *[f"{key}: {_q(value)}" for key, value in article.extra.items()],
        "---",
        "",
        article.summary,
        "",
        # Hugo の一覧に出す抜粋（.Summary）を要約の段落だけにする
        "<!--more-->",
        "",
    ]
    if article.key_points:
        lines += ["## 要点", ""]
        lines += [f"- {p}" for p in article.key_points]
        lines.append("")
    lines.append(f"[元記事を読む]({_link_target(article.source_url)})")
    lines.append("")
    return "\n".join(lines)


def article_path(out_dir: Path, article: Article) -> Path:
    local = article.date.astimezone(JST)
    return out_dir / f"{local:%Y}" / f"{local:%m}" / f"{article.id}.md"


def write(out_dir: Path, article: Article) -> Path:
    path = article_path(out_dir, article)
    path.parent.mkdir(parents=True, exist_ok=True)
    ensure_section_indexes(out_dir, article.date)
    path.write_text(render(article), encoding="utf-8", newline="\n")
    return path


def ensure_section_indexes(out_dir: Path, date: datetime) -> None:
    """年・月のフォルダに _index.md を置き、Hugo の月別ページ（セクション）にする。"""
    local = date.astimezone(JST)
    year_dir = out_dir / f"{local:%Y}"
    month_dir = year_dir / f"{local:%m}"
    for folder, title in ((year_dir, f"{local.year}年"), (month_dir, f"{local.year}年{local.month}月")):
        index = folder / "_index.md"
        if not index.exists():
            folder.mkdir(parents=True, exist_ok=True)
            index.write_text(f"---\ntitle: {_q(title)}\n---\n", encoding="utf-8", newline="\n")


def read_front_matter(path: Path) -> dict | None:
    """記事の Markdown から front matter を読む。読めなければ None。"""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end < 0:
        return None
    try:
        data = yaml.safe_load(text[4:end])
    except yaml.YAMLError:
        return None
    return data if isinstance(data, dict) else None


def article_files(out_dir: Path) -> list[Path]:
    if not out_dir.exists():
        return []
    return sorted(p for p in out_dir.rglob("*.md") if not p.name.startswith("_"))


def existing_ids(out_dir: Path) -> set[str]:
    if not out_dir.exists():
        return set()
    return {p.stem for p in out_dir.rglob("*.md") if not p.name.startswith("_")}
