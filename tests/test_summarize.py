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
