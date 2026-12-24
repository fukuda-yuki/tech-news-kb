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
about: "判定専用AIと生成AIを問い合わせ仕分けで比較した検証記事"
digest_summary: "判定専用のGemini Decision 2は、各カテゴリの確率を返すモデルで、出力トークンが発生せず安く速い。架空のEC問い合わせ60件で汎用のGemini Heliumと比べると、明確な単一カテゴリの仕分けでは正解率が90%で並び、処理時間は約4分の1、コストは約58分の1だった。一方、あいまいな案件や情報抽出は精度が伸びず、生成モデルが必要になる。仕分けをDecision 2に任せ、抽出が必要な案件だけHeliumに回す二段構えは、精度をほぼ落とさずにコストを半分以下に抑えられる。"
priority_reason: "AI判定モデルの実測比較で実務の判断材料になる"
site_name: "Qiita"
reactions: "いいね 19・ストック 2"
---

判定専用モデルGemini Decision 2と汎用生成モデルGemini Heliumを、架空のECサイト問い合わせ60件で比較した検証記事である。単一カテゴリの明確な仕分けではDecision 2が正解率90%で、Heliumと同等の精度を約4分の1の時間と約58分の1のコストで処理できた。あいまいな案件や情報抽出が必要な案件は生成モデルの出番だとしている。Decision 2で仕分けし、抽出が必要な案件だけHeliumに回す二段構えは、全件Heliumより大幅にコストを抑えられると結論づけている。

<!--more-->

## 要点

- 単一カテゴリの明確な仕分けは、Decision 2 単体で正解率90%と Helium と同等だった
- あいまいな案件や注文番号・希望日などの抽出は、Helium のような生成モデルが必要
- 仕分けは Decision 2、抽出が必要な案件だけ Helium に回す二段構えでコストを半分以下に抑えられる

[元記事を読む](https://qiita.com/y-miyake/items/1de2507472f6252d3a48)
