---
title: "AWS WAFの国外ブロックから検索エンジンのクローラーをBot Controlで除外する"
original_title: "AWS WAFの国外ブロックから検索エンジンのクローラーをBot Controlで除外する"
source_url: "https://zenn.dev/myatti/articles/155b888b556ff0"
feed_id: "zenn-trend"
date: 2026-12-29T09:28:32+09:00
collected_at: 2026-12-30T10:46:04+09:00
categories: ["解説・考察"]
technologies: ["AI エージェント"]
sources: ["Zenn"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "セキュリティ"
level: "normal"
about: "AWS WAFで国外ブロックをしつつ検索クローラーを通す設定方法"
digest_summary: "国外アクセスをブロックすると検索クローラーも止まるため、Bot Controlで本物のボットに verified ラベルを付け、ラベルのない国外アクセスだけBlockする構成を提案している。Googlebotを名乗る偽物は403になり、Googleのリッチリザルトテストやbingbotは通過した。ルールの順序を逆にするとクローラーも止まること、攻撃URLはCore rule setで止まることも確認している。AWSが検証した他のボットも通るため、AIクローラーなどの扱いには注意が必要。"
priority_reason: "セキュリティ話題で具体的な検証結果があるため"
site_name: "Zenn"
reactions: "いいね 8"
---

国内向けサイトで国外アクセスをWAFでブロックすると、Googlebotなどの検索クローラーも止まってしまう問題を扱っている。Bot Controlで本物のボットに verified ラベルを付け、ラベルのない国外アクセスだけをBlockする構成を実際に組んで検証した。偽のGooglebotは止まり、本物のGoogleやBingのクローラーは通った。Allowで通す方式だと攻撃的なURLも素通りするため、Allowは使わず国外ブロックの対象から外す形にしている。

<!--more-->

## 要点

- Bot Controlを全ルールCountで先に置き、verified ラベルを付けてから国外ブロックを評価させる順序が要点
- verified をAllowすると後段のCore rule setの検査を飛ばすため、攻撃的なURLが通ってしまう
- 国外ブロックだけでは日本国内のIP経由の攻撃は防げないので、脆弱性対策は別に必要

[元記事を読む](https://zenn.dev/myatti/articles/155b888b556ff0)
