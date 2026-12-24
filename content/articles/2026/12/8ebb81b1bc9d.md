---
title: "Spannerを初めて使って分かった、普通のRDBとは違う癖"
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
topic: "言語・フレームワーク・DB"
level: "normal"
about: "Cloud Spannerを使い始めて分かった、RDBと異なる4つの仕様上の癖"
digest_summary: "Spannerは行を主キー順に複数サーバーへ分割するため、連番や時刻の主キーは書き込みが1台に偏る。公式推奨のUUIDバージョン4を使うのがよい。PENDING_COMMIT_TIMESTAMPで書いた行はコミット前のためTHEN RETURNで返せず、同一トランザクション内での読み取りも制限される。インターリーブは親子行を近くに置き結合を速めるが、主キーの制約があり後から戻すにはテーブル再作成が必要になる。古いデータの読み取りは既定1時間、最大7日まで。"
priority_reason: "具体的な仕様の癖と理由が書かれており、関心の高い話題ではないため normal"
site_name: "Qiita"
reactions: "いいね 16・ストック 1"
---

RDBと同じ感覚でCloud Spannerを使い始めた筆者が、戸惑った4つの癖をまとめた記事。主キーに連番や時刻を使うと書き込みが1台に集中するため、UUIDバージョン4が推奨される。PENDING_COMMIT_TIMESTAMPは同じトランザクションでのTHEN RETURNや読み取りを制限する。インターリーブは親子行を近くに保存して結合を速くするが、主キーの制約があり後から戻せない。古いデータの読み取りは既定で1時間、最大7日までしか遡れない。

<!--more-->

## 要点

- 主キーを連番や時刻にするとホットスポットが起き、UUIDバージョン4の利用が推奨される
- PENDING_COMMIT_TIMESTAMPを使うと、同じトランザクションでTHEN RETURNや対象テーブルのSELECTができない
- インターリーブは親子行を近くに置く仕組みだが、後から元に戻すのが難しいので設計段階で判断する

[元記事を読む](https://qiita.com/k-nakatani/items/806293d454190e72ee92)
