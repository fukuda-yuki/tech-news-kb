---
title: "既存の FastAPI に2行足すだけで MCP サーバーが作れるようになったので試してみた"
original_title: "既存の FastAPI に2行足すだけで MCP サーバーが作れるようになったので試してみた | DevelopersIO"
source_url: "https://dev.classmethod.jp/articles/fastapi-official-mcp-server/"
feed_id: "hatena-it"
date: 2027-01-01T17:06:12+09:00
collected_at: 2027-01-02T10:49:15+09:00
categories: ["解説・考察"]
technologies: ["Azure", "Python", "AI エージェント", "MCP"]
sources: ["はてなブックマーク IT"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "言語・フレームワーク・DB"
level: "normal"
about: "FastAPI の既存 API を MCP サーバー化し AgentCore から呼ぶ手順"
digest_summary: "FastAPI 0.169.0 の公式 MCP 対応で、既存 API に app.mcp() と @mcp.tool を足すだけで MCP サーバーを作れることを示している。ローカルの Claude Code からの呼び出しを確認したあと、ECS 上の同じ API を AgentCore Runtime の Strands エージェントから呼び出す構成を Terraform 付きで紹介する。筆者は、既存のバックエンドをそのまま AI エージェントに使わせやすい点を利点として挙げている。"
priority_reason: "公式機能の具体的な手順と構成が示されている"
site_name: "dev.classmethod.jp"
reactions: "ブックマーク 40"
---

FastAPI 0.169.0 で公式に MCP サーバー機能が入ったため、既存の社員一覧 API に 2 行を足して MCP 化する手順を試した記事。ローカルの Claude Code から呼び出せることを確認し、その後 ECS 上の FastAPI を Amazon Bedrock AgentCore のエージェント（Strands Agents 製）から呼び出す構成を Terraform で組んでいる。FastAPI の API 認証と MCP 認証は別扱いになるため、MCP 側の認証漏れに注意が必要だと述べている。既存のバックエンドをそのまま AI エージェントに使わせやすい点を評価している。

<!--more-->

## 要点

- app.mcp() と @mcp.tool を既存のエンドポイントに足すだけで、同じ処理を MCP ツールとして公開できる
- API の認証と MCP の認証は別物なので、MCP 側にも認証をかける必要がある
- ECS 上のサーバーを呼ぶには FASTMCP_HTTP_ALLOWED_HOSTS で接続元ホストを許可する設定が必要

[元記事を読む](https://dev.classmethod.jp/articles/fastapi-official-mcp-server/)
