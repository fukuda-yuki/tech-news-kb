---
title: ".NET 11 における AI の新機能"
original_title: "What’s new for AI in .NET 11"
source_url: "https://devblogs.microsoft.com/dotnet/whats-new-for-ai-dotnet-11/"
feed_id: "dotnet-blog"
date: 2026-12-18T03:05:00+09:00
collected_at: 2026-12-25T07:55:33+09:00
categories: ["新機能・アップデート"]
technologies: [".NET", "C#", "OpenAI", "Claude", "LLM・生成 AI"]
sources: [".NET Blog"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "言語・フレームワーク・DB"
level: "normal"
about: ".NET 11 で広がった AI スタックの全体像と各機能の状態"
digest_summary: "MEAI を中心とした .NET の AI 関連ライブラリが、モデル利用からデータ取り込み、文書抽出、評価まで幅広い処理をカバーするようになったと説明している。アプリはアブストラクションに対してコードを書き、接続するプロバイダーを変えるだけでモデルやサービスを入れ替えられる。実験的な API は設計が固まっていても詳細が変わる可能性がある一方、IChatClient やツール、テレメトリーなどは安定版として利用できる。"
priority_reason: "技術の全体像を示す発表で、具体的な変更点も多い"
site_name: ".NET Blog"
reactions: ""
---

Microsoft.Extensions.AI を中心とした .NET の AI スタックが、.NET 11 のリリースサイクルでモデル利用、ルーティング、文書抽出、データ取り込み、音声、ツール、評価などの領域に広がったことを紹介している。アプリは処理内容をアブストラクションで記述し、接続先のプロバイダーを差し替えるだけでモデルの変更に対応できる設計になっている。OpenAI と Anthropic の公式 SDK が IChatClient を提供するため、ベンダーごとの SDK を使いながら同じコードでモデルを呼び出せる例も示されている。ルーティングや決定、文書抽出などは実験的機能で、安定版になるまで仕様が変わる可能性があると明記されている。

<!--more-->

## 要点

- IChatClient は OpenAI と Anthropic の公式 SDK から取得でき、ベンダーごとの SDK を残したまま同じアプリコードで複数モデルを呼べる
- ルーティング、決定、文書抽出、音声などは実験的で、診断 ID MEAI001 を抑制して該当コードでのみ使う必要がある
- 各機能はアブストラクションとプロバイダーに分かれており、必要なものだけを個別に導入できる

[元記事を読む](https://devblogs.microsoft.com/dotnet/whats-new-for-ai-dotnet-11/)
