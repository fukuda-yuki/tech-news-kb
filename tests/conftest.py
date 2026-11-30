from pathlib import Path

import pytest

from collector.config import load_feeds, load_taxonomy

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"


@pytest.fixture
def taxonomy():
    return load_taxonomy(ROOT / "config/taxonomy.yml")


@pytest.fixture
def feeds_config():
    return load_feeds(ROOT / "config/feeds.yml")


@pytest.fixture
def sample_feed_xml() -> bytes:
    return (FIXTURES / "sample_feed.xml").read_bytes()
