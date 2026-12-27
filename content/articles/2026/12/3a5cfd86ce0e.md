---
title: "40年以上前の端末を最新Debianにつないだらsystemdが勝手に情報を送信していた話"
original_title: "40年以上前の端末を最新Debianにつないだらsystemdが勝手に情報を送信していた話 ―Debian開発者が遭遇した“新旧技術の接触事故” | gihyo.jp"
source_url: "https://gihyo.jp/article/2026/12/daily-linux-261225"
feed_id: "hatena-it"
date: 2026-12-25T19:01:07+09:00
collected_at: 2026-12-27T09:20:58+09:00
categories: ["解説・考察"]
technologies: ["Azure"]
sources: ["はてなブックマーク IT"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "その他"
level: "normal"
about: "systemdが端末へ送るOSC 3008制御シーケンスが古い端末で問題を起こした件"
digest_summary: "Debian開発者が1983年製の端末を最新Debianにつないだところ、画面に意味不明な文字列が出て操作できなくなった。調査の結果、systemdのシェル用スクリプトがOSC 3008によって端末へ機械固有のmachine-idなどを送信していたことが分かった。この仕様には認証がなく、OSC非対応の端末では制御文字列が表示されてしまう。無効化手順も次のアップグレードで再び有効化され、デフォルト動作の見直しが必要だと筆者は主張している。"
priority_reason: "具体的な事例だが手順や数字の検証は少ない"
site_name: "gihyo.jp"
reactions: "ブックマーク 18"
---

Debian開発者のJohn Goerzenが、1983年製のシリアル端末ADDS Viewpoint/3A+を古いAlphaマシンのコンソールとして使おうとしたところ、画面が正しく表示されない問題に遭遇した。原因を調べると、systemdが配布する80-systemd-osc-context.shがbashのプロンプト表示にフックし、OSC 3008という端末制御シーケンスで機械固有のmachine-idなどを端末へ送っていた。この端末はOSCに対応しないため、制御文字列がそのまま画面に出ていた。無効化の手順も、次のsystemdアップグレードで再び有効化されてしまい、単純なリンク削除では解決しなかった。Goerzenは互換性とセキュリティの両面から、デフォルトで有効化する設計を問題視している。

<!--more-->

## 要点

- systemdがbashのPROMPT_COMMANDとPS0にフックし、OSC 3008で端末へコンテキスト情報を送っていた
- OSC 3008には認証がなく、古い端末では制御文字列が画面にそのまま表示される
- シンボリックリンクを削除しても次のsystemdアップグレードで再び有効化された

[元記事を読む](https://gihyo.jp/article/2026/12/daily-linux-261225)
