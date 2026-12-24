---
title: "Spannerを初めて使って分かった、普通のRDBとは違う癖をまとめてみた"
original_title: "Spannerを初めて使って分かった、普通のRDBとは違う癖をまとめてみた"
source_url: "https://qiita.com/k-nakatani/items/806293d454190e72ee92"
feed_id: "qiita-trend"
date: 2026-12-23T15:11:58+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["Azure"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "設計・アーキテクチャ"
level: "normal"
about: "Cloud Spannerを使う際に普通のRDBと異なる4つの仕様上の癖について"
digest_summary: "Spannerは行を主キー順に範囲で分割して複数サーバーに配置するため、連番や時刻の主キーは書き込みが最後の範囲に集中する。公式推奨のUUIDバージョン4を使うのが安全だ。コミット時刻の列は同一トランザクション内での扱いに制約があり、THEN RETURNでも値を返せない。インターリーブは子行を親の隣に置いて結合を速くできるが、一度設定すると変更が難しい。古いデータの読み取りは既定1時間、最大7日までに限られる。"
priority_reason: "Spannerの設計上の注意点が具体的に示されているため"
site_name: "Qiita"
reactions: "いいね 16・ストック 1"
---

Cloud SpannerをRDBと同じ感覚で使い始めた筆者が、つまずいた4つの癖をまとめた記事。主キーに連番や時刻を使うと書き込みが1台に偏ること、コミット時刻列は同じトランザクション内で扱いに制約があること、インターリーブで子行を親の隣に保存できること、古い時点のデータを読めることを、データを複数サーバーに分散する仕組みと結びつけて説明している。

<!--more-->

## 要点

- 主キーを連番や時刻にするとホットスポットが生じるため、UUIDバージョン4などランダムな値を使う
- PENDING_COMMIT_TIMESTAMP()を使うと、THEN RETURNで値を返せず、同一トランザクションでの読み取りも制限される
- インターリーブは保存場所を決めるため後から変更しにくく、テーブル設計の段階で検討すべき

[元記事を読む](https://qiita.com/k-nakatani/items/806293d454190e72ee92)
