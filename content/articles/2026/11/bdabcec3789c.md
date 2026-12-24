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
about: "Flutter 製天気アプリでのすりガラス表現による描画の重さと、その軽量化の工夫について"
digest_summary: "すりガラス風の BackdropFilter は、画面に並んだカードの数だけ毎フレーム重いぼかし計算が走るため、Android 実機でのスクロールがカクカクになった。筆者はぼかしと影を外し、光の当たり方を模した 3 段階グラデーションと白いフチで見た目を保った。カード単位の RepaintBoundary でスクロール中の再描画もなくし、ぼかしは 1 枚だけ enableBlur で残す設計にしたという内容である。"
priority_reason: "focus 外で具体的な手法と原因分析はあるが数字の比較は少ない"
site_name: "Qiita"
reactions: "いいね 15・ストック 1"
---

天気アプリのすりガラス風カードを Android 実機でスクロールすると、BackdropFilter によるぼかし処理が画面内のカードの数だけ毎フレーム走り、描画が重くなって引っかかっていた。筆者は背景がシンプルなグラデーションである点に着目し、ぼかしと影を外して左上から光が当たるグラデーションと白いフチで擬似的なガラス感を出した。さらにカード単位で RepaintBoundary を使ってスクロール中の再描画を減らし、ぼかしは 1 枚だけ使う enableBlur スイッチで残した。

<!--more-->

## 要点

- 背景が単色に近い場面では、重い BackdropFilter を使わなくてもグラデーションと白いフチでガラス感は出せる
- RepaintBoundary はカード単位で包み、描画結果をキャッシュしてスクロール中の描き直しを減らす
- 本物のぼかしは、後ろに文字や写真が通るメニューバーなど 1 枚だけに限定して使う

[元記事を読む](https://qiita.com/raphael-kawabata/items/1899cf9e81ca52756b19)
