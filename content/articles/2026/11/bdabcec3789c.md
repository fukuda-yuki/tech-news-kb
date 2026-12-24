---
title: "アプリがカクカク重い原因は「すりガラス」だった！スマホをサクサク軽くした工夫"
original_title: "アプリがカクカク重い原因は「すりガラス」だった！スマホをサクサク軽くした工夫"
source_url: "https://qiita.com/raphael-kawabata/items/1899cf9e81ca52756b19"
feed_id: "qiita-trend"
date: 2026-11-30T00:05:40+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["Microsoft Foundry"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "言語・フレームワーク・DB"
level: "normal"
about: "Flutterでぼかしを多用したUIが重い原因と、軽くする3つの工夫について"
digest_summary: "すりガラス風のカードを10枚並べたFlutterアプリは、BackdropFilterのぼかし処理が毎フレーム繰り返されてAndroidでカクカクした。背景が単色に近いなら、ぼかしの代わりに斜めのグラデーションと白いフチで同じような見た目を作れる。さらにRepaintBoundaryでカードを画像として保持すると、スクロール中の描き直しが減る。ぼかしは画面下のメニューなど1枚だけに限って使うのが良いという結論になっている。"
priority_reason: "具体的な原因と改善内容が書かれているため"
site_name: "Qiita"
reactions: "いいね 15・ストック 1"
---

Flutterの天気アプリでカードをすりガラス風にしたところ、Androidの実機でスクロールがカクカクになった。原因はBackdropFilterによるぼかし処理が画面内のカード枚数分、毎フレーム走ることだった。筆者は背景がシンプルなグラデーションなので、ぼかしを使わず光の反射風のグラデーションと白いフチで代用した。さらにRepaintBoundaryでカードをキャッシュし、スクロール中の描き直しを減らした。本当にぼかしたい1枚だけに使うスイッチも残した。

<!--more-->

## 要点

- 背景がシンプルなら、BackdropFilterのぼかしは見た目の差がほとんどなく、重さだけが増える
- 斜めの3段階グラデーションと細い白いフチで、ぼかさなくてもガラス風の見た目は作れる
- RepaintBoundaryでカード単位に描画結果をキャッシュすると、スクロール中の再描画を減らせる

[元記事を読む](https://qiita.com/raphael-kawabata/items/1899cf9e81ca52756b19)
