---
title: "Spannerを初めて使って分かった、普通のRDBとは違う癖をまとめてみた"
original_title: "Spannerを初めて使って分かった、普通のRDBとは違う癖をまとめてみた"
source_url: "https://qiita.com/k-nakatani/items/806293d454190e72ee92"
feed_id: "qiita-trend"
date: 2026-12-23T15:11:58+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["Claude", "GitHub（全般）"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "設計・アーキテクチャ"
level: "normal"
about: "Cloud SpannerをRDBと同じ感覚で使って見つけた、Spannerならではの癖4つ"
digest_summary: "Spannerでは行を主キー順に分割して複数サーバーに配置するため、連番や時刻を主キーにすると新しい行が最後の範囲に集中し、書き込みが1台に偏る。公式がすすめるUUIDバージョン4を使うとよい。PENDING_COMMIT_TIMESTAMP()を使った行は同じトランザクションで読めず、THEN RETURNでも返せない。インターリーブは親子の行を近くに保存して結合を速くするが、後から変えにくいので設計時に検討すべきだと結論づけている。"
priority_reason: "Spannerの設計上の癖を具体的に整理しており参考になる"
site_name: "Qiita"
reactions: "いいね 16・ストック 1"
---

Cloud SpannerをRDBと同じ感覚で使ううちに出会った、Spannerならではの挙動を4つ整理した記事。主キーに連番や時刻を使うと書き込みが1台に集中すること、コミット時刻の列を同じトランザクションで読むと制約があること、インターリーブで子テーブルを親の近くに保存できることを説明している。過去時点のデータを読む機能も紹介し、保持期間の上限にも触れている。多くの癖はデータを複数サーバーに分けて持つ仕組みに由来するとまとめている。

<!--more-->

## 要点

- 主キーを連番や現在時刻にするとホットスポットが起きるため、UUIDバージョン4などランダムな値を使うのがよい
- PENDING_COMMIT_TIMESTAMP()で書いた行は同じトランザクション内で読めず、THEN RETURNでも返せない
- インターリーブは子の行を親の近くに保存する仕組みで、一度設定すると後から変更しにくいので設計段階で検討する

[元記事を読む](https://qiita.com/k-nakatani/items/806293d454190e72ee92)
