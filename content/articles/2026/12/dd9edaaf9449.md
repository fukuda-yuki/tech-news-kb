---
title: "JetBrains 版 Copilot の Automations cron トリガーなどのアップデート"
original_title: "Automations cron trigger and more in Copilot for JetBrains"
source_url: "https://blog.github.com/changelog/2026-12-24-automations-cron-trigger-and-more-in-copilot-for-jetbrains/"
feed_id: "github-changelog"
date: 2026-12-25T04:35:18+09:00
collected_at: 2026-12-25T07:55:33+09:00
categories: ["新機能・アップデート"]
technologies: ["GitHub Copilot", "VS Code", "MCP"]
sources: ["GitHub Changelog"]
model: "claude-haiku-5-5"
digest: "releases"
digest_title: "JetBrains 版 Copilot、cron 実行や MCP 入力要求への応答を追加"
status: "改善"
priority: "low"
digest_summary: "JetBrains 版の Copilot で、インラインチャットから Copilot Chat への会話の引き継ぎや cron による自動化の予約が可能になった。MCP の入力要求への応答にも対応した。"
deadline: ""
availability: ""
priority_reason: "JetBrains 版のみの話のため低"
products: ["Copilot"]
---

JetBrains 版の GitHub Copilot に、インラインチャットの内容を Copilot Chat へ引き継ぐ機能が加わった。自動化タスクを cron で定期実行する設定がプレビューとして提供され、実行中の処理も停止できるようになった。リモート環境からのセッション開始や、MCP サーバーからの入力要求への応答にも対応した。さらに、カスタム HTTP プロキシの対象から内部ホストを外せるようになった。

<!--more-->

## 要点

- インラインチャットの会話を Copilot Chat に移し、未承認の変更も引き継げるようになった
- cron トリガーによる定期実行が自動化機能にプレビューとして追加された
- 設定の No proxy for に内部ホストを入れると、プロキシを通さず直接接続できる

[元記事を読む](https://blog.github.com/changelog/2026-12-24-automations-cron-trigger-and-more-in-copilot-for-jetbrains/)
