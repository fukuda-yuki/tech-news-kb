"""state/ 配下の状態ファイル。

- feeds.json: フィードごとの取り込み開始日時。初回だけ「今 - lookback_days」を記録し、
  それより古い記事は以後も取り込まない
- tag-candidates.json: taxonomy にない技術名の候補と件数。自動では taxonomy に追加しない
"""

from __future__ import annotations

import json
from datetime import datetime, timedelta
from pathlib import Path

from . import JST


def _load(path: Path) -> dict:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def _save(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    path.write_text(text, encoding="utf-8", newline="\n")


class FeedState:
    def __init__(self, path: Path):
        self.path = path
        self._data = _load(path)
        self.changed = False

    def since(self, feed_id: str, now: datetime, lookback_days: int) -> datetime:
        entry = self._data.get(feed_id)
        if entry and entry.get("since"):
            return datetime.fromisoformat(entry["since"])
        since = now - timedelta(days=lookback_days)
        self._data[feed_id] = {"since": since.astimezone(JST).isoformat(timespec="seconds")}
        self.changed = True
        return since

    def save(self) -> None:
        if self.changed:
            _save(self.path, self._data)


class TagCandidates:
    def __init__(self, path: Path):
        self.path = path
        self._data = _load(path)
        self.changed = False

    def add(self, names: list[str], seen_at: datetime) -> None:
        day = seen_at.astimezone(JST).date().isoformat()
        for name in names:
            entry = self._data.setdefault(name, {"count": 0, "first_seen": day})
            entry["count"] += 1
            entry["last_seen"] = day
            self.changed = True

    def save(self) -> None:
        if self.changed:
            _save(self.path, self._data)

    def as_dict(self) -> dict:
        return dict(self._data)
