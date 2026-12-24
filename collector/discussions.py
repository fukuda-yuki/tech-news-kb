"""GitHub Discussions の作成と更新（GraphQL API）。

タイトルと本文に埋めた目印で既存の Discussion を探し、あれば本文を書き換え、なければ作る。

Actions の GITHUB_TOKEN は Discussion を作成・削除できるが、本文の更新はできない
（2026-12-25 に実測。GraphQL の updateDiscussion も REST の PATCH も断られる）。
そのため更新を断られたときは、新しく作ってから古いものを消す。コメントが付いている古いものは消さずに残す。
更新できるトークン（個人のアクセストークンなど）を渡せば、同じ Discussion を書き換える。
"""

from __future__ import annotations

import httpx

API_URL = "https://api.github.com/graphql"
USER_AGENT = "tech-news-kb-collector/0.1"

_REPO_QUERY = """
query($owner: String!, $name: String!) {
  repository(owner: $owner, name: $name) {
    id
    discussionCategories(first: 50) { nodes { id name } }
  }
}
"""
_LIST_QUERY = """
query($owner: String!, $name: String!, $category: ID!) {
  repository(owner: $owner, name: $name) {
    discussions(first: 100, categoryId: $category, orderBy: {field: CREATED_AT, direction: DESC}) {
      nodes { id title url }
    }
  }
}
"""
_BODY_QUERY = "query($id: ID!) { node(id: $id) { ... on Discussion { body comments { totalCount } } } }"
_CREATE = """
mutation($repo: ID!, $category: ID!, $title: String!, $body: String!) {
  createDiscussion(input: {repositoryId: $repo, categoryId: $category, title: $title, body: $body}) {
    discussion { url }
  }
}
"""
_UPDATE = """
mutation($id: ID!, $body: String!) {
  updateDiscussion(input: {discussionId: $id, body: $body}) { discussion { url } }
}
"""


_DELETE = """
mutation($id: ID!) {
  deleteDiscussion(input: {id: $id}) { discussion { number } }
}
"""


class DiscussionsError(Exception):
    pass


class DiscussionsClient:
    def __init__(self, token: str, repository: str, category: str, client: httpx.Client | None = None):
        if "/" not in repository:
            raise DiscussionsError(f"リポジトリは owner/name の形で指定する: {repository!r}")
        self._owner, self._name = repository.split("/", 1)
        self._category = category
        self._client = client or httpx.Client(timeout=30.0)
        self._headers = {"Authorization": f"Bearer {token}", "User-Agent": USER_AGENT}
        self._ids: tuple[str, str] | None = None

    def __enter__(self) -> "DiscussionsClient":
        return self

    def __exit__(self, *exc) -> None:
        self._client.close()

    def _gql(self, query: str, variables: dict) -> dict:
        try:
            response = self._client.post(API_URL, json={"query": query, "variables": variables}, headers=self._headers)
            response.raise_for_status()
            payload = response.json()
        except (httpx.HTTPError, ValueError) as e:
            raise DiscussionsError(f"GitHub API を呼べませんでした: {e}") from e
        if payload.get("errors"):
            raise DiscussionsError("; ".join(str(err.get("message")) for err in payload["errors"]))
        return payload.get("data") or {}

    def _repo_and_category(self) -> tuple[str, str]:
        if self._ids is None:
            repo = self._gql(_REPO_QUERY, {"owner": self._owner, "name": self._name}).get("repository")
            if not repo:
                raise DiscussionsError("リポジトリが見つかりません")
            categories = {c["name"]: c["id"] for c in repo["discussionCategories"]["nodes"]}
            if self._category not in categories:
                raise DiscussionsError(
                    f"Discussions のカテゴリ {self._category!r} がありません（あるもの: {', '.join(categories) or 'なし'}）"
                )
            self._ids = (repo["id"], categories[self._category])
        return self._ids

    def upsert(self, title: str, marker: str, body: str) -> tuple[str, str]:
        """(行ったこと, URL) を返す。行ったことは「作成」「更新」「作り直し」「変更なし」のどれか。"""
        repo_id, category_id = self._repo_and_category()
        data = self._gql(_LIST_QUERY, {"owner": self._owner, "name": self._name, "category": category_id})
        for node in data["repository"]["discussions"]["nodes"]:
            if node["title"] != title:
                continue
            detail = self._gql(_BODY_QUERY, {"id": node["id"]}).get("node") or {}
            current = detail.get("body") or ""
            if marker not in current:
                continue  # 同じ題名でも、この仕組みが作ったものでなければ触らない
            if current.strip() == body.strip():
                return "変更なし", node["url"]
            try:
                self._gql(_UPDATE, {"id": node["id"], "body": body})
                return "更新", node["url"]
            except DiscussionsError as e:
                if "not accessible" not in str(e):
                    raise
            # 更新を断られた（Actions のトークン）。先に新しいものを作り、できてから古いものを消す
            url = self._create(repo_id, category_id, title, body)
            if (detail.get("comments") or {}).get("totalCount"):
                return "作り直し（コメントのある古いものは残した）", url
            self._gql(_DELETE, {"id": node["id"]})
            return "作り直し", url
        return "作成", self._create(repo_id, category_id, title, body)

    def _create(self, repo_id: str, category_id: str, title: str, body: str) -> str:
        created = self._gql(_CREATE, {"repo": repo_id, "category": category_id, "title": title, "body": body})
        return created["createDiscussion"]["discussion"]["url"]
