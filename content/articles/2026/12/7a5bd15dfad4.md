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
topic: "AI を使った開発"
level: "normal"
about: "判定専用モデルと生成モデルを問い合わせ仕分けで比較した検証"
digest_summary: "架空のECサイトの日本語問い合わせ60件で、判定専用のGemini Decision 2と汎用のGemini Heliumを比較した。明確な単一カテゴリの仕分けでは両者とも正解率90%で、処理時間はDecision 2が0.34秒、Heliumが1.46秒だった。あいまいな問い合わせでは精度差がわずかで、情報抽出はDecision 2では非対応だった。仕分けをDecision 2に任せ、抽出が必要な案件だけHeliumに回す構成で、全件Heliumよりコストを大きく減らせると結論づけている。"
priority_reason: "AI 仕分けの具体的な数字比較があり関心が高い"
site_name: "Qiita"
reactions: "いいね 20・ストック 2"
---

架空のECサイトの日本語問い合わせ60件を使い、判定専用モデルGemini Decision 2と汎用生成モデルGemini Heliumを比べた検証記事である。単一カテゴリの明確な仕分けでは両者の正解率が90%で並び、処理時間とコストはDecision 2が大きく優れた。あいまいな問い合わせでは精度差が小さく、情報抽出が必要な場面ではHeliumが必要になる。仕分けはDecision 2に任せ、抽出が必要な案件だけHeliumに回す二段構えは、全件Heliumより大幅に安く済むと示している。

<!--more-->

## 要点

- 単一カテゴリの明確な仕分けなら、Decision 2 は Helium と同じ正解率を約4分の1の時間で出せた
- 情報抽出が必要な案件は Decision 2 では扱えず、生成モデルの出番になる
- 仕分けは Decision 2、抽出が必要な案件だけ Helium に回す構成で、全件 Helium より大幅にコストを抑えられる

[元記事を読む](https://qiita.com/y-miyake/items/1de2507472f6252d3a48)
