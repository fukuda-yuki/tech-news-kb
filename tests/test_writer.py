from datetime import datetime, timezone
from pathlib import Path

import yaml

from collector.writer import Article, article_path, existing_ids, render, write


def make_article(**overrides) -> Article:
    values = dict(
        id="abcdef123456",
        title='日本語タイトル "引用" つき',
        original_title="Original: Title",
        source_url="https://example.com/post (1)",
        feed_id="github-blog",
        source_name="GitHub Blog",
        date=datetime(2026, 11, 30, 16, 0, tzinfo=timezone.utc),  # JST では 12/1 01:00
        collected_at=datetime(2026, 12, 1, 6, 0, tzinfo=timezone.utc),
        categories=["新機能・アップデート"],
        technologies=["GitHub Copilot", "VS Code"],
        summary="要約です。",
        key_points=["要点 1", "要点 2"],
        model="claude-haiku-5-5",
    )
    values.update(overrides)
    return Article(**values)


def parse_front_matter(text: str) -> dict:
    assert text.startswith("---\n")
    end = text.index("\n---\n", 4)
    return yaml.safe_load(text[4:end])


def test_front_matter_fields():
    fm = parse_front_matter(render(make_article()))
    assert fm["title"] == '日本語タイトル "引用" つき'
    assert fm["original_title"] == "Original: Title"
    assert fm["source_url"] == "https://example.com/post (1)"
    assert "url" not in fm  # Hugo の予約語は使わない
    assert fm["feed_id"] == "github-blog"
    assert fm["categories"] == ["新機能・アップデート"]
    assert fm["technologies"] == ["GitHub Copilot", "VS Code"]
    assert fm["sources"] == ["GitHub Blog"]
    assert fm["model"] == "claude-haiku-5-5"
    assert fm["date"].isoformat() == "2026-12-01T01:00:00+09:00"


def test_body_has_summary_points_and_link():
    text = render(make_article())
    body = text.split("\n---\n", 1)[1]
    assert "要約です。" in body
    assert "## 要点" in body
    assert "- 要点 1" in body
    assert "[元記事を読む](https://example.com/post%20%281%29)" in body


def test_no_key_points_section_when_empty():
    assert "## 要点" not in render(make_article(key_points=[]))


def test_path_uses_jst_year_month():
    path = article_path(Path("out"), make_article())
    assert path.as_posix() == "out/2026/12/abcdef123456.md"


def test_write_creates_month_section_indexes(tmp_path):
    write(tmp_path, make_article())
    assert "title: \"2026年\"" in (tmp_path / "2026/_index.md").read_text(encoding="utf-8")
    assert "title: \"2026年12月\"" in (tmp_path / "2026/12/_index.md").read_text(encoding="utf-8")
    # 記事 ID の判定には _index.md を含めない
    assert existing_ids(tmp_path) == {"abcdef123456"}
