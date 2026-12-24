---
title: "アプリがカクカク重い原因は「すりガラス」だった！スマホをサクサク軽くした工夫"
original_title: "アプリがカクカク重い原因は「すりガラス」だった！スマホをサクサク軽くした工夫"
source_url: "https://qiita.com/raphael-kawabata/items/1899cf9e81ca52756b19"
feed_id: "qiita-trend"
date: 2026-11-30T00:05:40+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["Visual Studio", "Azure"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "フロントエンド"
level: "normal"
about: "Flutterのすりガラス風カードでスクロールが重くなった原因と、軽くするための対策について"
digest_summary: "筆者は天気アプリのすりガラス風カード10枚がBackdropFilterのぼかし計算で毎フレーム重くなり、Androidでカクカクしたと説明する。ぼかしをやめ、左上から光が当たる3段階の透明度グラデーションと細い白いフチで代用することで、ぼかし計算をほぼゼロにできたとしている。また、RepaintBoundaryでカード単位に包んで描画結果を再利用すると、スクロール中の描き直しが減ると述べる。本物のぼかしは、背面に文字や写真が通るメニューバーなど1枚だけで使うのが適切だと結論づけている。"
priority_reason: "Flutterの描画最適化を具体的に示した実践記事"
site_name: "Qiita"
reactions: "いいね 15・ストック 1"
---

Flutterの天気アプリで、すりガラス風カードをBackdropFilterで10枚並べたところ、Androidの実機でスクロールがカクカクになった。原因は画面更新のたびに各カードへぼかし計算が走ることだった。対策として、ぼかしの代わりに左上から光が当たる3段階のグラデーションと白いフチで擬似ガラス感を出し、ぼかしは必要な1枚だけ有効にできるスイッチを用意した。さらにRepaintBoundaryでカードを画像として保持し、スクロール中の描き直しを減らした。

<!--more-->

## 要点

- 背景がシンプルなら、重いBackdropFilterを使わなくても斜めグラデーションと白いフチでガラス感を出せる
- RepaintBoundaryでカード単位に包むと、スクロール中の再描画を減らせる
- 本物のぼかしは背面に文字や写真が流れるメニューバーなど1枚だけに限定する

[元記事を読む](https://qiita.com/raphael-kawabata/items/1899cf9e81ca52756b19)
