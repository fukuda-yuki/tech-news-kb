---
title: "NET 11 における AI の新機能"
original_title: "What’s new for AI in .NET 11"
source_url: "https://devblogs.microsoft.com/dotnet/whats-new-for-ai-dotnet-11/"
feed_id: "dotnet-blog"
date: 2026-12-18T03:05:00+09:00
collected_at: 2026-12-25T07:55:33+09:00
categories: ["新機能・アップデート"]
technologies: [".NET", "C#", "OpenAI", "Claude", "GitHub（全般）"]
sources: [".NET Blog"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "AI を使った開発"
level: "normal"
about: ".NET 11 で広がった AI スタックの新機能と安定度の概要"
digest_summary: "Microsoft.Extensions.AI を土台に、モデル接続、データ取り込み、ツール、評価を抽象化したライブラリ群が .NET 11 で拡充された。IChatClient は OpenAI と Anthropic の SDK からそのまま得られ、アプリは抽象化に対してコードを書き、差し替えはプロバイダー側で行える。ルーティングや文書抽出などは実験的で、設計は固まりつつあるが変更の可能性がある。利用者は必要な部品だけを選び、実験的 API は該当箇所だけ診断を抑制して試せる。"
priority_reason: "AI 開発の基盤動向をまとめた概要記事のため"
site_name: ".NET Blog"
reactions: ""
---

Microsoft.Extensions.AI を中心とした .NET の AI スタックが、.NET 11 の開発サイクルでモデル利用、データ取り込み、ツール呼び出し、評価などの領域に広がったことを紹介する記事。各機能はプロバイダーを差し替えてもアプリ側のコードを変えずに済む抽象化として設計されている。IChatClient は OpenAI と Anthropic の公式 SDK から取得でき、同じコードで複数モデルを呼び分けられる例が示されている。ルーティング、決定、文書抽出、データ取り込みなどは実験的 API として扱われ、診断コードを抑制して個別に使う形になる。

<!--more-->

## 要点

- IChatClient は OpenAI と Anthropic の公式 SDK から取得でき、アプリのコードを一度書けば複数のモデルを切り替えて使える
- ChatOptions.Reasoning で推論の強さと返却される思考内容を指定できる
- ルーティング・決定・文書抽出・データ取り込みなどは実験的で、MEAI001 などの診断を抑制して部分的に使う

[元記事を読む](https://devblogs.microsoft.com/dotnet/whats-new-for-ai-dotnet-11/)
