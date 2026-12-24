---
title: "Spannerを初めて使って分かった、普通のRDBとは違う癖をまとめてみた"
original_title: "Spannerを初めて使って分かった、普通のRDBとは違う癖をまとめてみた"
source_url: "https://qiita.com/k-nakatani/items/806293d454190e72ee92"
feed_id: "qiita-trend"
date: 2026-12-23T15:11:58+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["GitHub（全般）"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "データ・分析"
level: "pick"
about: "Cloud Spannerを初めて使って分かったRDBと違う4つの癖について"
digest_summary: "Spannerは行を主キー順に範囲で分割して複数サーバーに配置するため、連番や時刻の主キーは書き込みが1台に偏る。公式がすすめるUUIDバージョン4を使うのがよい。PENDING_COMMIT_TIMESTAMPを使うとTHEN RETURNでの取得や同一トランザクション内のSELECTができなくなる。インターリーブで子テーブルを親の隣に保存すると結合が速くなるが、後から変えるのは大変。過去時点の読み取りは既定で1時間、最大7日までしか遡れない。"
priority_reason: "具体的なエラー事例と設計上の注意が多く、実務に役立つ"
site_name: "Qiita"
reactions: "いいね 16・ストック 1"
---

Cloud SpannerをRDBと同じ感覚で使い始めた筆者が、つまずいた癖を4つ整理した記事。主キーを連番や時刻にすると書き込みが1台に集中すること、PENDING_COMMIT_TIMESTAMPを使うとTHEN RETURNや同一トランザクション内のSELECTが制限されること、インターリーブで子の行を親の隣に保存できることを紹介している。過去時点の読み取りは既定1時間、最大7日までに限られる。多くの癖はデータを複数サーバーに分散して持つ仕組みに由来すると筆者は述べ、主キーとインターリーブは後から変えにくいので先に設計で考えるべきだと結論づけている。

<!--more-->

## 要点

- 主キーを連番や現在時刻にすると、書き込みが最後の範囲を持つ1台に集中するので、UUIDバージョン4などランダムな値を使う
- PENDING_COMMIT_TIMESTAMPを使った行はTHEN RETURNで返せず、同じトランザクション内でそのテーブルをSELECTできない
- インターリーブは親子の行を近くに保存する仕組みで、一度設定すると元に戻すにはテーブルの作り直しが必要

[元記事を読む](https://qiita.com/k-nakatani/items/806293d454190e72ee92)
