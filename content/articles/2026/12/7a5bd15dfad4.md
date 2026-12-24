---
title: "判定専用のGemini Decision 2はどこまで使えるのか、Gemini Heliumと問い合わせ仕分けで比べてみた"
original_title: "判定専用のGemini Decision 2はどこまで使えるのか、Gemini Heliumと問い合わせ仕分けで比べてみた"
source_url: "https://qiita.com/y-miyake/items/1de2507472f6252d3a48"
feed_id: "qiita-trend"
date: 2026-12-23T18:25:59+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["GitHub Copilot"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "その他"
level: "normal"
about: "判定専用のGemini Decision 2と生成モデルGemini Heliumを問い合わせ仕分けで比較した検証"
digest_summary: "架空のECサイト問い合わせ60件で、Decision 2は単一カテゴリの仕分けでHeliumと同じ正解率90%を約4分の1の時間、約58分の1のコストで処理できた。あいまいな案件では確率が0.949から0.746に下がり、人間確認へ回す目安になる。注文番号や希望日の抽出はDecision 2では非対応のため、抽出が必要な案件だけHeliumに回す二段構えが有効とされる。"
priority_reason: "AI API の使い分けに関する具体的な数値検証で有用"
site_name: "Qiita"
reactions: "いいね 19・ストック 2"
---

架空のECサイトの日本語問い合わせ60件を使い、判定専用モデルGemini Decision 2と汎用生成モデルGemini Heliumを仕分けと情報抽出で比較した検証記事。単一カテゴリの明確な仕分けではDecision 2が正解率90%で同等の精度を、処理時間と料金の両面で大きく下回るコストで実現した。一方、注文番号や希望日の抽出が必要な案件は生成モデルの出番となる。仕分けはDecision 2、抽出が必要な案件だけHeliumに回す二段構えは、全件Heliumと比べてコストを半分以下に抑えられると結論づけている。

<!--more-->

## 要点

- 単一カテゴリの明確な仕分けなら、Decision 2 単体で正解率90%と実用的な精度が得られ、処理時間と料金も大きく抑えられる
- 情報抽出が必要なタスクはDecision 2では対応できず、Heliumなど生成モデルが必要になる
- 仕分けはDecision 2、抽出が必要な案件だけHeliumに回す構成で、全件Heliumより大幅にコストを削減できる

[元記事を読む](https://qiita.com/y-miyake/items/1de2507472f6252d3a48)
