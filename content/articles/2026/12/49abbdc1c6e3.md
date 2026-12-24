---
title: "AI 使用量 REST API でモデル別のトークン内訳を取得可能に"
original_title: "Per-model token breakdown in the AI usage REST API"
source_url: "https://blog.github.com/changelog/2026-12-02-per-model-token-breakdown-in-the-ai-usage-rest-api/"
feed_id: "github-changelog"
date: 2026-12-03T03:22:05+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["新機能・アップデート"]
technologies: ["GitHub（全般）"]
sources: ["GitHub Changelog"]
model: "claude-haiku-5-5"
digest: "releases"
digest_title: "AI 使用量 API でモデル別トークン内訳を取得可能に"
status: "改善"
priority: "mid"
digest_summary: "AI クレジット使用量の REST API が、モデルごとの入力・出力・画像・キャッシュのトークン数を返すようになった。既存のフィルタと権限はそのまま使える。計測は 2026 年 12 月 1 日の使用分から始まる。"
deadline: ""
availability: "Copilot Business・Copilot Enterprise の管理者、および Copilot 個人向けの利用者が利用可能"
priority_reason: "新しく使えるようになった機能で、対応は必須でない"
products: ["Copilot", "Account Management"]
---

GitHub REST API の AI クレジット使用量エンドポイントで、モデルごとのトークン数を取得できるようになった。入力・出力・画像・キャッシュの計 6 種類の生トークン数が、価格や割引を加味しない形で返される。既存のフィルタや権限はそのまま使え、既存の API を使っていれば追加の設定なしで新しいフィールドが応答に現れる。トークン数の計測は 2026 年 12 月 1 日の使用分から始まり、それ以前の期間は 0 が返る。

<!--more-->

## 要点

- AI クレジット使用量の API で、入力・出力・画像・キャッシュのトークン数をモデル別に取得できる
- 既存の期間・ユーザー・モデルのフィルタと権限がそのまま使える
- 2026 年 12 月 1 日より前の期間はトークン項目が 0 になるため、過去分は使用量レポートをダウンロードする

[元記事を読む](https://blog.github.com/changelog/2026-12-02-per-model-token-breakdown-in-the-ai-usage-rest-api/)
