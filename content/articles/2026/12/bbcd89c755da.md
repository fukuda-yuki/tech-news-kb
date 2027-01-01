---
title: "React + Supabase で名刺アプリを作りました"
original_title: "React + Supabase で名刺アプリを作りました"
source_url: "https://qiita.com/hiroshi_buildup/items/a552b289330e1b037138"
feed_id: "qiita-trend"
date: 2026-12-31T17:00:41+09:00
collected_at: 2027-01-01T10:47:05+09:00
categories: ["事例・ベストプラクティス"]
technologies: ["GitHub Actions", "TypeScript"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "言語・フレームワーク・DB"
level: "brief"
about: "React と Supabase で作った名刺アプリの学びを振り返る個人制作記事"
digest_summary: ""
priority_reason: "手順や数字の検証が薄く、一般的な学びの振り返り"
site_name: "Qiita"
reactions: "いいね 3・ストック 0"
---

ID を入力すると、その人のデジタル名刺が表示される React と Supabase の名刺アプリを作った記録。動的ルーティングで ID ごとのページを出し、スキルは中間テーブルで多対多に表現した。GitHub Actions では push 時のテスト・デプロイと、毎朝前日以前のデータを消す Cron バッチを動かしている。テストは vi.mock で Supabase の取得関数を差し替えて行った。筆者は画面作成からDB設計、テスト、自動化までを一通り経験できたと振り返っている。

<!--more-->

## 要点

- URL の一部を useParams で受け取り、ID ごとに名刺ページを切り替えられる
- 1 人が複数スキルを持ち、1 スキルを複数人が持つ関係は中間テーブルで表す
- テストでは vi.mock で Supabase の取得関数を置き換え、決まったデータで検証する

[元記事を読む](https://qiita.com/hiroshi_buildup/items/a552b289330e1b037138)
