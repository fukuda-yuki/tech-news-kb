import json
from types import SimpleNamespace

import httpx
import anthropic
import pytest

from collector.summarize import ClaudeSummarizer, FatalSummaryError, SummaryError


class FakeMessages:
    def __init__(self, response=None, error=None):
        self.response = response
        self.error = error
        self.calls = []

    def create(self, **kwargs):
        self.calls.append(kwargs)
        if self.error:
            raise self.error
        return self.response


def fake_client(messages: FakeMessages):
    return SimpleNamespace(messages=messages)


def response(payload, stop_reason="end_turn"):
    return SimpleNamespace(
        stop_reason=stop_reason,
        content=[SimpleNamespace(type="text", text=json.dumps(payload, ensure_ascii=False))],
    )


PAYLOAD = {
    "title_ja": "タイトル",
    "summary_ja": "要約。",
    "key_points": ["点"],
    "category": "セキュリティ",
    "technologies": ["GitHub Actions"],
    "new_technology_candidates": [],
}


def test_parses_structured_output_and_sends_schema(taxonomy, monkeypatch):
    monkeypatch.setenv("CLAUDE_MODEL", "claude-test-model")
    messages = FakeMessages(response(PAYLOAD))
    s = ClaudeSummarizer(taxonomy, client=fake_client(messages))
    result = s.summarize("Title", "https://e.com/a", "body")
    assert result.title_ja == "タイトル"
    assert result.technologies == ["GitHub Actions"]
    call = messages.calls[0]
    assert call["model"] == "claude-test-model"
    schema = call["output_config"]["format"]["schema"]
    assert schema["properties"]["category"]["enum"] == taxonomy.categories


def test_refusal_is_a_per_article_error(taxonomy):
    s = ClaudeSummarizer(taxonomy, client=fake_client(FakeMessages(response(PAYLOAD, "refusal"))), model="m")
    with pytest.raises(SummaryError):
        s.summarize("t", "u", "x")


def _status_error(cls, status):
    req = httpx.Request("POST", "https://api.anthropic.com/v1/messages")
    return cls("boom", response=httpx.Response(status, request=req), body=None)


def test_auth_error_is_fatal(taxonomy):
    err = _status_error(anthropic.AuthenticationError, 401)
    s = ClaudeSummarizer(taxonomy, client=fake_client(FakeMessages(error=err)), model="m")
    with pytest.raises(FatalSummaryError):
        s.summarize("t", "u", "x")


def test_server_error_skips_article(taxonomy):
    err = _status_error(anthropic.InternalServerError, 500)
    s = ClaudeSummarizer(taxonomy, client=fake_client(FakeMessages(error=err)), model="m")
    with pytest.raises(SummaryError):
        s.summarize("t", "u", "x")


def test_digest_schema_and_prompt_depend_on_the_kind(taxonomy):
    from collector.config import DigestGuides
    from collector.summarize import build_schema, build_system_prompt, raw_summary_from_dict

    guides = DigestGuides(releases="principle: 手を動かすか", articles="principle: 読む価値", topics=("Claude Code", "その他"))
    base = build_schema(taxonomy)
    releases = build_schema(taxonomy, "releases")
    articles = build_schema(taxonomy, "articles", guides.topics)
    assert "priority" not in base["properties"]
    assert releases["properties"]["priority"]["enum"] == ["high", "mid", "low"]
    assert articles["properties"]["topic"]["enum"] == ["Claude Code", "その他"]
    assert set(releases["required"]) == set(releases["properties"])
    assert set(articles["required"]) == set(articles["properties"])
    assert "手を動かすか" in build_system_prompt("releases", guides)
    assert "読む価値" in build_system_prompt("articles", guides)
    assert "criteria" not in build_system_prompt("", guides)

    data = {"title_ja": "t", "summary_ja": "s", "key_points": [], "category": "c", "technologies": [], "new_technology_candidates": [],
            "topic": "Claude Code", "level": "pick", "about": " 何の話 ", "digest_summary": "x", "priority_reason": "r"}
    assert raw_summary_from_dict(data, "articles").digest["about"] == "何の話"
    assert raw_summary_from_dict(data).digest == {}


def test_clean_digest_replaces_unknown_values():
    from collector.classify import clean_digest

    r = clean_digest("releases", {"priority": "urgent", "status": "GA", "deadline": "来月", "digest_summary": "x", "availability": ""})
    assert (r["priority"], r["deadline"], r["digest_summary"]) == ("mid", "", "x")
    m = clean_digest("releases", {"priority": "high", "status": "モデル", "deadline": "2027-01-05", "digest_summary": "x"})
    assert (m["priority"], m["deadline"], m["digest_summary"]) == ("low", "2027-01-05", "")
    a = clean_digest("articles", {"topic": "謎", "level": "brief", "about": "a", "digest_summary": "x"}, ("テスト・品質", "その他"))
    assert (a["topic"], a["level"], a["digest_summary"]) == ("その他", "brief", "")
