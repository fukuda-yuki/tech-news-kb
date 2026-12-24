---
title: "判定専用のGemini Decision 2はどこまで使えるのか、Gemini Heliumと問い合わせ仕分けで比べてみた"
original_title: "判定専用のGemini Decision 2はどこまで使えるのか、Gemini Heliumと問い合わせ仕分けで比べてみた"
source_url: "https://qiita.com/y-miyake/items/1de2507472f6252d3a48"
feed_id: "qiita-trend"
date: 2026-12-23T18:25:59+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["事例・ベストプラクティス"]
technologies: ["GitHub Copilot"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "AI を使った開発"
level: "normal"
about: "判定専用モデルと生成モデルを問い合わせ仕分けで比べた検証記事"
digest_summary: "架空のECサイトの日本語問い合わせ60件で、判定専用のGemini Decision 2と生成モデルのGemini Heliumを比較した。単一カテゴリの仕分けは両者とも正解率90%で、Decision 2は処理時間とコストが大幅に小さかった。抽出が必要な案件はDecision 2に対応がなく、生成モデルが必要になる。仕分けはDecision 2、抽出が必要な案件だけHeliumに回す二段構えで、全件Heliumより約56%コストを抑えられた。"
priority_reason: "AIモデルの比較検証で、数値と構成が具体的"
site_name: "Qiita"
reactions: "いいね 19・ストック 2"
---

架空のECサイトの日本語問い合わせ60件を使い、判定専用モデルGemini Decision 2と汎用生成モデルGemini Heliumを仕分けと情報抽出で比較している。単一カテゴリの明確な仕分けではDecision 2だけで同等の正解率を、より短時間・低コストで得られた。抽出が必要な案件やあいまいな案件では生成モデルの出番になる。Decision 2の確率を閾値として使い、生成モデルへ回す二段構えも試し、精度を大きく落とさずにコストを半分以下に抑えられたと報告している。

<!--more-->

## 要点

- 単一カテゴリの明確な仕分けなら、Decision 2 は Helium と同じ正解率90%を約4分の1の時間、約58分の1のコストで処理できた
- 本文からの情報抽出が必要なタスクでは Decision 2 は非対応で、生成モデルが必要になる
- Decision 2 の第一候補の確率が下がった案件は、人間の確認や上位の思考レベルへ回す目安として使える

[元記事を読む](https://qiita.com/y-miyake/items/1de2507472f6252d3a48)
