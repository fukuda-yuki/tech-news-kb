---
title: "実装して体感する『AIが買い物をする未来』"
original_title: "実装して体感する『AIが買い物をする未来』 / 開発者向けブログ・イベント | GMO Developers"
source_url: "https://developers.gmo.jp/technology/89555/"
feed_id: "hatena-it"
date: 2026-12-24T07:11:49+09:00
collected_at: 2026-12-25T10:03:23+09:00
categories: ["解説・考察"]
technologies: ["Claude", "GitHub（全般）"]
sources: ["はてなブックマーク IT"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "その他"
level: "normal"
about: "AIエージェントがECサイトで商品を購入する仕組みをUCPで実装した例"
digest_summary: "AIエージェントがユーザーの依頼に沿って商品を探し、ECサイトのチェックアウトAPIにIDと数量を送って購入手続きを進める流れを、UCPの仕様に沿って示している。ECサイトはBusiness Profileで対応機能を公開し、価格は自社の商品マスタから算出する。決済は既存のカート画面へ移動して行うため、既存の決済基盤を活かせる構成になる。"
priority_reason: "AI購買の仕組みを具体的に示す解説だが話題は対象外"
site_name: "developers.gmo.jp"
reactions: "ブックマーク 11"
---

AIエージェントがユーザーに代わって商品を選び、ECサイトのカートに入れるまでを、UCP（Universal Commerce Protocol）で実装した例を紹介している。ECサイトは /.well-known/ucp で Business Profile を公開し、チェックアウトセッション API に商品IDと数量だけを送る。価格はECサイト側の商品マスタで算出し、決済はfincode byGMOを使ってECサイトのカート画面で行う構成になっている。記事は一例の紹介であり、実サービスでの動作やセキュリティを保証するものではないと断っている。

<!--more-->

## 要点

- AIエージェントとECサイトは UCP の Business Profile と Checkout Capability の共通仕様でやりとりする
- 価格はAIエージェントから受け取らず、ECサイト側の商品マスタを参照して算出する
- 決済はAIとの会話内で完結させず、カート画面へリダイレクトしてfincode byGMOで行う

[元記事を読む](https://developers.gmo.jp/technology/89555/)
