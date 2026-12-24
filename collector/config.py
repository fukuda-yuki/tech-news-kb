"""config/feeds.yml と config/taxonomy.yml の読み込み。"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

_FEED_ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class ConfigError(Exception):
    pass


DIGEST_KINDS = ("", "releases", "articles")


@dataclass(frozen=True)
class Feed:
    id: str
    name: str
    url: str
    enabled: bool = True
    # どの Discussion に載せるか。"releases" / "articles" / ""（載せない）
    digest: str = ""
    # true なら公開日で足切りしない（トレンドやブックマーク数で選ばれたフィード用）
    trending: bool = False
    # このフィードだけ取り込み日数を変えるとき。None なら settings の値
    lookback_days: int | None = None
    # WordPress 形式のフィードを ?paged=N でさかのぼる最大ページ数
    max_pages: int = 1
    # 公開日がこの日数より古い記事は取り込まない（0 なら制限なし）
    max_age_days: int = 0
    # ブックマーク数がこの数以上か、タイトルに keywords のどれかを含むものだけ取り込む
    min_bookmarks: int = 0
    keywords: tuple[str, ...] = ()
    # ホスト名の末尾がこのどれかに一致する記事は取り込まない
    exclude_hosts: tuple[str, ...] = ()
    # URL にこの文字列を含む記事は取り込まない
    exclude_urls: tuple[str, ...] = ()


@dataclass(frozen=True)
class Settings:
    max_items_per_run: int = 50
    lookback_days: int = 7


@dataclass(frozen=True)
class FeedsConfig:
    settings: Settings
    feeds: list[Feed]


@dataclass
class Taxonomy:
    categories: list[str]
    technologies: list[str]
    # 小文字化した表記（正式名・別名）→ 正式名
    _lookup: dict[str, str] = field(default_factory=dict, repr=False)

    def canonical_technology(self, value: str) -> str | None:
        """正式名か別名なら正式名を返す。リストにない値なら None。"""
        return self._lookup.get(value.strip().lower())

    def is_category(self, value: str) -> bool:
        return value in self.categories


def load_feeds(path: Path) -> FeedsConfig:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    raw_settings = data.get("settings") or {}
    settings = Settings(
        max_items_per_run=int(raw_settings.get("max_items_per_run", 50)),
        lookback_days=int(raw_settings.get("lookback_days", 7)),
    )
    feeds: list[Feed] = []
    seen: set[str] = set()
    for raw in data.get("feeds") or []:
        feed_id = str(raw.get("id", ""))
        if not _FEED_ID_RE.match(feed_id):
            raise ConfigError(f"feeds.yml: id は英小文字とハイフンのみ: {feed_id!r}")
        if feed_id in seen:
            raise ConfigError(f"feeds.yml: id が重複しています: {feed_id}")
        seen.add(feed_id)
        if not raw.get("url") or not raw.get("name"):
            raise ConfigError(f"feeds.yml: {feed_id} に name と url が必要です")
        digest = str(raw.get("digest") or "")
        if digest not in DIGEST_KINDS:
            raise ConfigError(f"feeds.yml: {feed_id} の digest は releases / articles のどちらか: {digest!r}")
        lookback = raw.get("lookback_days")
        feeds.append(
            Feed(
                id=feed_id,
                name=str(raw["name"]),
                url=str(raw["url"]),
                enabled=bool(raw.get("enabled", True)),
                digest=digest,
                trending=bool(raw.get("trending", False)),
                lookback_days=int(lookback) if lookback is not None else None,
                max_pages=max(1, int(raw.get("max_pages", 1))),
                max_age_days=int(raw.get("max_age_days", 0)),
                min_bookmarks=int(raw.get("min_bookmarks", 0)),
                keywords=tuple(str(k) for k in raw.get("keywords") or []),
                exclude_hosts=tuple(str(h).lower() for h in raw.get("exclude_hosts") or []),
                exclude_urls=tuple(str(u) for u in raw.get("exclude_urls") or []),
            )
        )
    return FeedsConfig(settings=settings, feeds=feeds)


def load_taxonomy(path: Path) -> Taxonomy:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    categories = [str(c) for c in data.get("categories") or []]
    if not categories:
        raise ConfigError("taxonomy.yml: categories が空です")
    names: list[str] = []
    lookup: dict[str, str] = {}
    for raw in data.get("technologies") or []:
        name = str(raw["name"])
        names.append(name)
        for label in [name, *(raw.get("aliases") or [])]:
            key = str(label).strip().lower()
            if key in lookup and lookup[key] != name:
                raise ConfigError(f"taxonomy.yml: 表記 {label!r} が複数の技術に割り当てられています")
            lookup[key] = name
    return Taxonomy(categories=categories, technologies=names, _lookup=lookup)


@dataclass(frozen=True)
class DigestGuides:
    """Discussion 用の判定基準。YAML の本文をそのまま LLM に読ませる。"""

    releases: str = ""
    articles: str = ""
    # 技術記事の話題（config/priority-articles.yml の topics の name。並び順のまま）
    topics: tuple[str, ...] = ()


FALLBACK_TOPIC = "その他"


def load_digest_guides(root: Path) -> DigestGuides:
    releases_path = root / "config/priority.yml"
    articles_path = root / "config/priority-articles.yml"
    releases = releases_path.read_text(encoding="utf-8") if releases_path.exists() else ""
    articles = articles_path.read_text(encoding="utf-8") if articles_path.exists() else ""
    topics: list[str] = []
    if articles:
        data = yaml.safe_load(articles) or {}
        topics = [str(t["name"]) for t in data.get("topics") or [] if t.get("name")]
    if FALLBACK_TOPIC not in topics:
        topics.append(FALLBACK_TOPIC)
    return DigestGuides(releases=releases, articles=articles, topics=tuple(topics))
