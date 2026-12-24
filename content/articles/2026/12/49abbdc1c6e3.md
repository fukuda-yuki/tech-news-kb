---
title: "AI 使用量 REST API でモデル別のトークン内訳を取得可能に"
original_title: "Per-model token breakdown in the AI usage REST API"
source_url: "https://blog.github.com/changelog/2026-12-02-per-model-token-breakdown-in-the-ai-usage-rest-api/"
feed_id: "github-changelog"
date: 2026-12-03T03:22:05+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["新機能・アップデート"]
technologies: ["GitHub（全般）", "GitHub Copilot"]
sources: ["GitHub Changelog"]
model: "claude-haiku-5-5"
digest: "releases"
digest_title: "AI 使用量 API にモデル別トークン内訳が追加"
status: "変更"
priority: "mid"
digest_summary: "AI クレジット使用量 API の応答に、モデル別の入力・出力・画像・キャッシュのトークン数が加わった。既存のフィルタを使ってダッシュボードや社内ツールに取り込める。"
deadline: ""
availability: "Copilot Business・Copilot Enterprise の管理者、および Copilot for individuals の利用者が対象"
priority_reason: "新しく使えるようになった項目で、対応は任意"
products: ["Copilot", "Account Management"]
---

GitHub REST API の AI クレジット使用量エンドポイントで、モデルごとのトークン内訳を取得できるようになった。入力・出力・画像・キャッシュの 6 種類の生トークン数が、価格や割引を含まない形で各使用項目に含まれる。既存の期間・ユーザー・モデルのフィルタもそのまま使える。既存のエンタープライズ・組織・ユーザー向けエンドポイントを使っていれば、権限の変更なしで新しいフィールドが現れる。トークン数は 2026 年 12 月 1 日以降の使用分から記録され、それ以前は 0 が返る。

<!--more-->

## 要点

- AI クレジット使用量 API の各項目に、入力・出力・画像・キャッシュのトークン数 6 種類が追加された
- 期間・ユーザー・モデルのフィルタが使え、レポートをダウンロードせずに集計できる
- 2026 年 12 月 1 日より前の期間はトークン項目が 0 になるため、過去分は AI usage レポートを使う

[元記事を読む](https://blog.github.com/changelog/2026-12-02-per-model-token-breakdown-in-the-ai-usage-rest-api/)
