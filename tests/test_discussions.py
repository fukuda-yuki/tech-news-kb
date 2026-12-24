import json

import httpx
import pytest

from collector.discussions import DiscussionsClient, DiscussionsError

MARKER = "<!-- tech-news-kb:releases:2026-12 -->"


class FakeGitHub:
    def __init__(self, discussions, can_update=True):
        self.discussions = discussions  # id -> {"title", "body", "comments"}
        self.can_update = can_update
        self.calls = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        assert request.headers["Authorization"] == "Bearer t0ken"
        payload = json.loads(request.content)
        query, v = payload["query"], payload["variables"]
        self.calls.append(query.split("(")[0].strip())
        if "discussionCategories" in query:
            data = {"repository": {"id": "R1", "discussionCategories": {"nodes": [{"id": "C1", "name": "Announcements"}]}}}
        elif "discussions(first" in query:
            nodes = [{"id": k, "title": d["title"], "url": f"https://example.com/{k}"} for k, d in self.discussions.items()]
            data = {"repository": {"discussions": {"nodes": nodes}}}
        elif "node(id" in query:
            d = self.discussions[v["id"]]
            data = {"node": {"body": d["body"], "comments": {"totalCount": d.get("comments", 0)}}}
        elif "createDiscussion" in query:
            self.discussions["new"] = {"title": v["title"], "body": v["body"]}
            data = {"createDiscussion": {"discussion": {"url": "https://example.com/new"}}}
        elif "deleteDiscussion" in query:
            del self.discussions[v["id"]]
            data = {"deleteDiscussion": {"discussion": {"number": 1}}}
        elif "updateDiscussion" in query:
            if not self.can_update:
                return httpx.Response(200, json={"data": {"updateDiscussion": None}, "errors": [{"message": "Resource not accessible by integration"}]})
            self.discussions[v["id"]]["body"] = v["body"]
            data = {"updateDiscussion": {"discussion": {"url": f"https://example.com/{v['id']}"}}}
        else:
            return httpx.Response(200, json={"errors": [{"message": "unknown query"}]})
        return httpx.Response(200, json={"data": data})


def make(discussions, category="Announcements", can_update=True):
    fake = FakeGitHub(discussions, can_update)
    client = DiscussionsClient("t0ken", "owner/repo", category, client=httpx.Client(transport=httpx.MockTransport(fake)))
    return client, fake


def test_creates_when_missing():
    client, fake = make({"D1": {"title": "【見本】リリースノート 2026.12", "body": "sample"}})
    assert client.upsert("リリースノート 2026.12", MARKER, f"{MARKER}\nbody") == ("作成", "https://example.com/new")
    assert fake.discussions["new"]["title"] == "リリースノート 2026.12"


def test_updates_only_when_changed():
    client, fake = make({"D1": {"title": "リリースノート 2026.12", "body": f"{MARKER}\nold"}})
    assert client.upsert("リリースノート 2026.12", MARKER, f"{MARKER}\nnew")[0] == "更新"
    assert fake.discussions["D1"]["body"] == f"{MARKER}\nnew"
    assert client.upsert("リリースノート 2026.12", MARKER, f"{MARKER}\nnew\n")[0] == "変更なし"
    assert fake.calls.count("mutation") == 1


def test_same_title_without_marker_is_left_alone():
    client, fake = make({"D1": {"title": "リリースノート 2026.12", "body": "人が書いたもの"}})
    assert client.upsert("リリースノート 2026.12", MARKER, f"{MARKER}\nbody")[0] == "作成"
    assert fake.discussions["D1"]["body"] == "人が書いたもの"


def test_missing_category_is_an_error():
    client, _ = make({}, category="News")
    with pytest.raises(DiscussionsError, match="カテゴリ"):
        client.upsert("t", MARKER, "b")


def test_recreates_when_the_token_cannot_update():
    title = "リリースノート 2026.12"
    client, fake = make({"D1": {"title": title, "body": f"{MARKER}\nold"}}, can_update=False)
    assert client.upsert(title, MARKER, f"{MARKER}\nnew") == ("作り直し", "https://example.com/new")
    assert list(fake.discussions) == ["new"] and fake.discussions["new"]["body"] == f"{MARKER}\nnew"
    # 内容が同じなら何もしない
    assert client.upsert(title, MARKER, f"{MARKER}\nnew")[0] == "変更なし"


def test_recreate_keeps_an_old_discussion_that_has_comments():
    title = "リリースノート 2026.12"
    client, fake = make({"D1": {"title": title, "body": f"{MARKER}\nold", "comments": 2}}, can_update=False)
    action, url = client.upsert(title, MARKER, f"{MARKER}\nnew")
    assert action.startswith("作り直し（") and url == "https://example.com/new"
    assert set(fake.discussions) == {"D1", "new"}
