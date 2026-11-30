import json
from datetime import datetime, timedelta

from collector import JST
from collector.state import FeedState, TagCandidates

NOW = datetime(2026, 12, 1, 6, 0, tzinfo=JST)


def test_since_is_fixed_on_first_run_and_kept(tmp_path):
    path = tmp_path / "state/feeds.json"
    state = FeedState(path)
    assert state.since("a", NOW, 7) == NOW - timedelta(days=7)
    state.save()

    # 1 か月後でも、初回に決めた日時から取り込む（間が空いても取りこぼさない）
    later = FeedState(path)
    assert later.since("a", NOW + timedelta(days=30), 7) == NOW - timedelta(days=7)
    assert later.changed is False


def test_unchanged_state_is_not_written(tmp_path):
    path = tmp_path / "state/feeds.json"
    FeedState(path).save()
    assert not path.exists()


def test_tag_candidates_accumulate_across_runs(tmp_path):
    path = tmp_path / "state/tag-candidates.json"
    first = TagCandidates(path)
    first.add(["Zig", "Bun"], NOW)
    first.save()

    second = TagCandidates(path)
    second.add(["Zig"], NOW + timedelta(days=2))
    second.save()

    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["Zig"] == {"count": 2, "first_seen": "2026-12-01", "last_seen": "2026-12-03"}
    assert data["Bun"]["count"] == 1
