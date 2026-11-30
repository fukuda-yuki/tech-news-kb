"""LLM の出力を taxonomy で検証する。リストにない値は捨てる。"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field

from .config import Taxonomy
from .summarize import RawSummary

log = logging.getLogger(__name__)

MAX_KEY_POINTS = 3
MAX_TECHNOLOGIES = 5


@dataclass
class Classified:
    categories: list[str]
    technologies: list[str]
    key_points: list[str]
    # state/tag-candidates.json に記録する技術名の候補
    candidates: list[str] = field(default_factory=list)


def classify(raw: RawSummary, taxonomy: Taxonomy, *, context: str = "") -> Classified:
    categories: list[str] = []
    if taxonomy.is_category(raw.category):
        categories.append(raw.category)
    else:
        log.warning("taxonomy にないカテゴリを除外しました: %r %s", raw.category, context)

    technologies: list[str] = []
    candidates: list[str] = []
    for value in raw.technologies:
        name = taxonomy.canonical_technology(value)
        if name is None:
            log.warning("taxonomy にない技術を除外しました: %r %s", value, context)
            candidates.append(value)
        elif name not in technologies:
            technologies.append(name)
    if len(technologies) > MAX_TECHNOLOGIES:
        technologies = technologies[:MAX_TECHNOLOGIES]

    for value in raw.new_technology_candidates:
        # 既存の技術（別名を含む）は候補にしない
        if taxonomy.canonical_technology(value) is None:
            candidates.append(value)

    cleaned = []
    for c in candidates:
        c = c.strip()
        if c and c not in cleaned:
            cleaned.append(c)

    return Classified(
        categories=categories,
        technologies=technologies,
        key_points=raw.key_points[:MAX_KEY_POINTS],
        candidates=cleaned,
    )
