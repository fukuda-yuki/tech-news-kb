---
title: "アプリがカクカク重い原因は「すりガラス」だった！スマホをサクサク軽くした工夫"
original_title: "アプリがカクカク重い原因は「すりガラス」だった！スマホをサクサク軽くした工夫"
source_url: "https://qiita.com/raphael-kawabata/items/1899cf9e81ca52756b19"
feed_id: "qiita-trend"
date: 2026-11-30T00:05:40+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["Visual Studio", "C#"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "フロントエンド"
level: "normal"
about: "Flutterアプリのすりガラス風UIが重い原因と、軽量化の3つの工夫について"
digest_summary: "すりガラス風カードはBackdropFilterによるぼかしが重い原因で、カード数だけ毎フレームぼかし計算が走っていた。背景がシンプルなら、ぼかしの代わりに斜めグラデーションと白いフチで同じような見た目を作れる。RepaintBoundaryでカードをキャッシュしスクロール時の再描画を減らすと、Androidでも滑らかに動くようになった。本物のぼかしは必要な1枚だけに限定する方針が結論になっている。"
priority_reason: "Flutterの描画最適化を具体的に示すが、手順や数値比較は限定的"
site_name: "Qiita"
reactions: "いいね 15・ストック 1"
---

Flutterで作った天気アプリで、すりガラス風カードを10枚並べたところAndroid実機でスクロールがカクカクした。原因は背景をぼかすBackdropFilterで、画面更新のたびにカード数分のぼかし計算が走っていた。そこでぼかしと影をやめ、左上から光が当たる3段階グラデーションと白いフチで擬似的なガラス感を出した。さらにRepaintBoundaryでカードを一度描いてキャッシュし、スクロール時は再描画せず位置だけ動かすようにした。本物のぼかしは、後ろに文字や写真が通るメニューバーの1枚だけに限定するスイッチで残している。

<!--more-->

## 要点

- 背景がシンプルなら、BackdropFilterによるぼかしは見た目がほとんど変わらないのに描画コストだけが大きい
- グラデーションと白いフチを組み合わせれば、ぼかしなしでもガラス風の見た目を作れる
- RepaintBoundaryでカード単位にキャッシュすると、スクロール中の再描画を減らせる

[元記事を読む](https://qiita.com/raphael-kawabata/items/1899cf9e81ca52756b19)
