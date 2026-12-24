from datetime import date, datetime

from collector import JST, digest
from collector.digest import Entry, build_all, build_articles, build_releases, load_entries
from collector.writer import Article, write

TOPICS = ("GitHub Copilot", "テスト・品質", "その他")


def release(n, day, priority, **meta):
    base = {"digest": "releases", "priority": priority, "status": "改善", "digest_summary": f"要約{n}", "products": ["Copilot"]}
    return Entry(id=f"r{n}", title=f"変更{n}", url=f"https://example.com/r{n}", published=day, collected=day, meta={**base, **meta})


def article(n, collected, level="normal", topic="テスト・品質", published=None, **meta):
    base = {
        "digest": "articles",
        "level": level,
        "topic": topic,
        "about": f"話{n}",
        "digest_summary": "" if level == "brief" else f"中身{n}",
        "site_name": "Qiita",
        "reactions": "いいね 3",
    }
    return Entry(
        id=f"a{n}", title=f"記事{n}", url=f"https://example.com/a{n}", published=published or collected, collected=collected, meta={**base, **meta}
    )


def test_releases_are_grouped_by_week_then_priority():
    entries = [
        release(1, date(2026, 12, 1), "low"),
        release(2, date(2026, 12, 22), "mid", deadline="2027-01-29", availability="Enterprise のみ"),
        release(3, date(2026, 12, 23), "high"),
        release(4, date(2026, 12, 24), "mid", status="モデル", digest_summary=""),
        release(5, date(2026, 11, 30), "high"),  # 先月ぶんは入れない
    ]
    d = build_releases(entries, 2026, 12)
    assert d.title == "リリースノート 2026.12"
    assert d.marker in d.body
    assert "4 件（高 1 ／ 中 2 ／ 低 1）" in d.body
    body = d.body
    # 新しい週が上、週の中は 高 → 中
    assert body.index("## 12/22 〜 12/24") < body.index("## 12/1（")
    assert body.index("変更3") < body.index("変更4") < body.index("変更2") < body.index("変更1")
    assert "- **12/22** [変更2](https://example.com/r2) `改善` `Copilot` ／ 期日 **2027-01-29**" in body
    assert "<br>要約2<br>利用条件: Enterprise のみ" in body
    # モデルの記事はタイトルだけ
    assert "- **12/24** [変更4](https://example.com/r4) `モデル` `Copilot`\n" in body
    assert "変更5" not in body


def test_articles_are_grouped_by_topic_newest_first():
    week = date(2026, 12, 21)
    entries = [
        article(1, date(2026, 12, 22)),
        article(2, date(2026, 12, 24)),
        article(3, date(2026, 12, 24), level="pick"),
        article(4, date(2026, 12, 23), topic="GitHub Copilot", published=date(2026, 6, 30)),
        article(5, date(2026, 12, 23), level="brief", topic="その他"),
        article(6, date(2026, 12, 28)),  # 次の週
        article(7, date(2026, 12, 23), topic="知らない話題"),
    ]
    d = build_articles(entries, week, TOPICS)
    assert d.title == "技術記事 2026.12.21 〜 12.27"
    body = d.body
    assert "6 件（⭐ おすすめ 1 ／ 要約つき 4 ／ 一行だけ 1）" in body
    # 話題は設定の順、話題の中は新しい日が上（同じ日は ⭐ が先）
    assert body.index("## GitHub Copilot") < body.index("## テスト・品質") < body.index("## その他") < body.index("## 一行だけ")
    assert body.index("記事3") < body.index("記事2") < body.index("記事1")
    # 日付が先頭。古い記事には公開日を添える
    assert "- **12/24** ⭐ **[記事3](https://example.com/a3)** `Qiita` いいね 3" in body
    assert "- **12/23** **[記事4](https://example.com/a4)** `Qiita` いいね 3 （公開 6/30）" in body
    assert "<br>**何の話**: 話3<br>中身3" in body
    assert "- **12/23** [記事5](https://example.com/a5) `Qiita` `その他` — 話5" in body
    # 設定にない話題は最後の話題に入れる
    assert body.index("## その他") < body.index("記事7") < body.index("## 一行だけ")
    assert "記事6" not in body


def test_long_body_is_shortened_oldest_first(monkeypatch):
    monkeypatch.setattr(digest, "BODY_LIMIT", 1500)
    monkeypatch.setattr(digest, "SHRINK_STEP", 2)
    week = date(2026, 12, 21)
    entries = [article(n, date(2026, 12, 21 + n % 5), digest_summary="長" * 150) for n in range(12)]
    d = build_articles(entries, week, TOPICS)
    assert len(d.body) <= 1500
    assert "は一行だけにした" in d.body
    assert d.body.count("記事") == 12  # 記事そのものは消さない
    # いちばん新しい日の記事は要約つきのまま
    assert "**何の話**: 話4" in d.body


def test_build_all_picks_this_month_and_two_weeks():
    entries = [
        release(1, date(2026, 12, 30), "mid"),
        release(2, date(2027, 1, 1), "mid"),
        article(1, date(2026, 12, 24)),
        article(2, date(2026, 12, 29)),
        article(3, date(2026, 12, 1)),
    ]
    keys = [d.key for d in build_all(entries, date(2027, 1, 2), TOPICS)]
    assert keys == ["releases:2027-01", "releases:2026-12", "articles:2026-12-28", "articles:2026-12-21"]
    assert [d.key for d in build_all(entries, date(2026, 12, 16), TOPICS)] == ["releases:2026-12"]


def test_load_entries_reads_what_the_writer_wrote(tmp_path):
    common = dict(
        original_title="t", feed_id="f", source_name="S", categories=[], technologies=[], summary="s", key_points=[], model="m"
    )
    write(
        tmp_path,
        Article(
            id="aaa", title="題", source_url="https://example.com/x",
            date=datetime(2026, 12, 23, 23, 30, tzinfo=JST), collected_at=datetime(2026, 12, 25, 6, 0, tzinfo=JST),
            extra={"digest": "articles", "topic": "その他", "level": "normal", "about": "a: b", "digest_summary": "x"}, **common,
        ),
    )
    write(
        tmp_path,
        Article(
            id="bbb", title="対象外", source_url="https://example.com/y",
            date=datetime(2026, 12, 23, tzinfo=JST), collected_at=datetime(2026, 12, 25, tzinfo=JST), **common,
        ),
    )
    entries = load_entries(tmp_path)
    assert [e.id for e in entries] == ["aaa"]
    assert entries[0].published == date(2026, 12, 23)
    assert entries[0].collected == date(2026, 12, 25)
    assert entries[0].get("about") == "a: b"
