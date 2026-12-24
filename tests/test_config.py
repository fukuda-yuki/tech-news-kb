import pytest

from collector.config import ConfigError, load_feeds, load_taxonomy
from tests.conftest import ROOT


def write(tmp_path, name, text):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return path


def test_repository_config_is_valid():
    # 人が feeds.yml / taxonomy.yml を編集して壊したときに気づけるように
    feeds = load_feeds(ROOT / "config/feeds.yml")
    taxonomy = load_taxonomy(ROOT / "config/taxonomy.yml")
    assert feeds.feeds and taxonomy.categories and taxonomy.technologies
    assert len({f.name for f in feeds.feeds}) == len(feeds.feeds)  # ソース名が一覧で重ならない


def test_feed_defaults(tmp_path):
    cfg = load_feeds(write(tmp_path, "feeds.yml", "feeds:\n  - {id: a-b, name: A, url: https://a.example/feed}\n"))
    assert cfg.settings.max_items_per_run == 50
    assert cfg.settings.lookback_days == 7
    assert cfg.feeds[0].enabled is True


@pytest.mark.parametrize(
    "feeds",
    [
        "  - {id: Bad_ID, name: A, url: https://a.example/}\n",
        "  - {id: a, name: A, url: https://a.example/}\n  - {id: a, name: B, url: https://b.example/}\n",
        "  - {id: a, name: A}\n",
    ],
    ids=["invalid-id", "duplicate-id", "missing-url"],
)
def test_invalid_feeds_are_rejected(tmp_path, feeds):
    with pytest.raises(ConfigError):
        load_feeds(write(tmp_path, "feeds.yml", "feeds:\n" + feeds))


def test_alias_lookup_is_case_insensitive(tmp_path):
    tax = load_taxonomy(
        write(tmp_path, "taxonomy.yml", "categories: [c]\ntechnologies:\n  - {name: VS Code, aliases: [vscode]}\n")
    )
    assert tax.canonical_technology(" VSCode ") == "VS Code"
    assert tax.canonical_technology("Rust") is None
    assert tax.is_category("c") and not tax.is_category("C")


@pytest.mark.parametrize(
    "text",
    [
        "categories: []\ntechnologies: []\n",
        "categories: [c]\ntechnologies:\n  - {name: A, aliases: [x]}\n  - {name: B, aliases: [X]}\n",
    ],
    ids=["no-categories", "alias-shared-by-two"],
)
def test_invalid_taxonomy_is_rejected(tmp_path, text):
    with pytest.raises(ConfigError):
        load_taxonomy(write(tmp_path, "taxonomy.yml", text))


def test_feed_options_and_digest_guides(feeds_config):
    from collector.config import load_digest_guides

    feeds = {f.id: f for f in feeds_config.feeds}
    assert feeds["github-changelog"].digest == "releases" and feeds["github-changelog"].max_pages > 1
    assert feeds["github-blog"].digest == "articles" and not feeds["github-blog"].trending
    assert feeds["qiita-trend"].digest == "articles" and feeds["qiita-trend"].trending
    assert "itmedia.co.jp" in feeds["hatena-it"].exclude_hosts
    assert feeds["hatena-speakerdeck"].keywords == feeds["hatena-docswell"].keywords != ()

    guides = load_digest_guides(ROOT)
    assert guides.topics[0] == "GitHub Copilot" and guides.topics[-1] == "その他"
    assert "principle" in guides.releases and "principle" in guides.articles
