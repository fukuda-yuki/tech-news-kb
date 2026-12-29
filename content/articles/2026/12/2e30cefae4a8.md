---
title: "WebView アプリの音楽が、画面を消すと 2 曲目から止まる。Android と iOS で原因は別だった"
original_title: "WebView アプリの音楽が、画面を消すと 2 曲目から止まる。Android と iOS で原因は別だった"
source_url: "https://zenn.dev/herosoundiy/articles/96fcd2c266f74b"
feed_id: "zenn-trend"
date: 2026-12-29T07:09:52+09:00
collected_at: 2026-12-29T12:28:35+09:00
categories: ["解説・考察"]
technologies: ["Claude", "Azure"]
sources: ["Zenn"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "エディター・開発ツール"
level: "pick"
about: "WebView アプリで画面を消すと楽曲が止まる問題の Android と iOS 別の原因と対処"
digest_summary: "Android では、背面アプリがオーディオフォーカスを取るにはフォアグラウンドサービスが必要という Android 17 の制限が原因だった。ログの level: partial とフォーカス取り直しの無視から特定し、既存のビート用サービスを楽曲選択中も保持することで、約 24 分の連続再生で 7 回の切り替えがすべて受理された。iOS は <audio> の使い回し、UIBackgroundModes、Media Session API の 3 回の回避策がいずれも行き詰まり、再生をネイティブの AVPlayer に移して解決した。筆者は、Android で効いた手法を iOS に当てはめず、最初から別の経路を検討すべきだったと振り返っている。"
priority_reason: "具体的な原因特定と実測ログ・手順があるため"
site_name: "Zenn"
reactions: "いいね 0"
---

HTML/CSS/JS で作った音楽アプリを画面オフで再生し続けたい筆者が、Android と iOS で異なる原因に行き当たった記録。Android 17 のバックグラウンド音声制限でオーディオフォーカスが取れず、曲の切り替わりで止まっていた。フォアグラウンドサービスを楽曲の再生中も保持することで解決した。iOS は回避策 3 つが失敗し、再生そのものをネイティブ側の AVPlayer に移して対処した。JS のロジックは両 OS で 1 本に保った。

<!--more-->

## 要点

- Android 17 では背面アプリがフォアグラウンドサービスを動かしていないと、オーディオフォーカスを取れず次の曲が始まらない
- 楽曲の再生中もフォアグラウンドサービスを保持し、JS から HOLD と RELEASE の合図を送ることで Android の背面再生は解決した
- iOS では <audio> の工夫では背面の曲送りやロック画面操作が解決せず、AVPlayer によるネイティブ再生へ移して JS は変えずに対応した

[元記事を読む](https://zenn.dev/herosoundiy/articles/96fcd2c266f74b)
