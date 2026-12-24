---
title: "NET 11 における AI の新機能"
original_title: "What’s new for AI in .NET 11"
source_url: "https://devblogs.microsoft.com/dotnet/whats-new-for-ai-dotnet-11/"
feed_id: "dotnet-blog"
date: 2026-12-18T03:05:00+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["新機能・アップデート"]
technologies: [".NET", "C#", "OpenAI", "Azure", "MCP"]
sources: [".NET Blog"]
model: "claude-haiku-5-5"
---

Microsoft.Extensions.AI（MEAI）を中心とした .NET AI スタックが .NET 11 サイクルで大きく拡張された。チャットモデルの抽象化に加え、モデルのルーティングやフェイルオーバー、判断を型付きで返す IDecisionClient、ドキュメント抽出やデータ取り込み、音声入出力とリアルタイム会話が追加されている。ツール呼び出しではホストツールや MCP サーバー、承認フローが安定版になった。さらに OpenTelemetry 対応や評価レポートも強化され、利用者は処理内容をプロバイダーから切り離して実装できる。

<!--more-->

## 要点

- IChatClient は OpenAI や Anthropic の SDK から直接取得でき、推論オプションやキャッシュ・推論トークンの使用量も確認できるようになった
- RoutingChatClient や OrderedFailoverChatClient により、要求ごとのモデル選択と障害時のフォールバックを実装できる（実験的）
- Semantic Kernel 用ベクターストアコネクタは CommunityToolkit.VectorData へ移行し、Semantic Kernel のコネクタパッケージは非推奨になった

[元記事を読む](https://devblogs.microsoft.com/dotnet/whats-new-for-ai-dotnet-11/)
