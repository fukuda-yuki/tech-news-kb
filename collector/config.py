"""config/feeds.yml と config/taxonomy.yml の読み込み。"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

_FEED_ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class ConfigError(Exception):
    pass


@dataclass(frozen=True)
class Feed:
    id: str
    name: str
    url: str
    enabled: bool = True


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
        feeds.append(
            Feed(
                id=feed_id,
                name=str(raw["name"]),
                url=str(raw["url"]),
                enabled=bool(raw.get("enabled", True)),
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
