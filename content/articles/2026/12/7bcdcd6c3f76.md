---
title: "【AIエージェント開発/運用入門 第2章】素の boto3 で Bedrock Converse API を一通り触ってわかった「フレームワークが欲しくなる理由」"
original_title: "【AIエージェント開発/運用入門 第2章】素の boto3 で Bedrock Converse API を一通り触ってわかった「フレームワークが欲しくなる理由」"
source_url: "https://qiita.com/NOVITA1116/items/8e2990276236520fad90"
feed_id: "qiita-trend"
date: 2026-12-26T22:06:21+09:00
collected_at: 2026-12-28T09:33:54+09:00
categories: ["解説・考察"]
technologies: ["LLM・生成 AI", "AI エージェント", "Python"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "言語・フレームワーク・DB"
level: "normal"
about: "boto3 だけで Bedrock Converse API を使い、推論モデルの扱いとツール利用の大変さを確かめた記事"
digest_summary: "Converse API の converse と converse_stream、additionalModelRequestFields、toolUse と toolResult を gpt-oss-120b で順に試している。推論モデルは思考ブロックが混ざるため、キーの有無で判定する必要があった。Claude 用の thinking は gpt-oss では無視され、reasoning_effort は出力トークンが 77 から 34 に減ったことで効果が確認できた。ツール1つを1回呼ぶだけで約90行になり、筆者はエージェントの仕組みを理解するには素の API が役立ったと結論づけている。"
priority_reason: "具体的な検証と数字があり、Bedrock 利用者に参考になる"
site_name: "Qiita"
reactions: "いいね 3・ストック 0"
---

書籍のハンズオンに沿って、boto3 だけで Bedrock Converse API の基本呼び出し、ストリーミング、思考設定、ツール利用を gpt-oss-120b で試した記録。推論モデルはレスポンスに思考ブロックが混ざるため、テキストブロックだけを取り出す必要があった。Claude 用の thinking 設定は gpt-oss では黙って無視され、reasoning_effort で効果を確認できた。ツール1つを1回呼ぶだけで約90行になり、ループや履歴管理などを自分で書く大変さが分かったと筆者は振り返っている。

<!--more-->

## 要点

- 推論モデルは content[0] が思考ブロックになるため、text を持つブロックだけを取り出す必要がある
- additionalModelRequestFields はモデルごとに設定が違い、間違っていてもエラーにならず無視されることがあるので、トークン数などで確かめる
- ツール利用ではループ、ツール定義の二重管理、エラー処理など段取りのコードが多く、フレームワークで肩代わりしたい理由になる

[元記事を読む](https://qiita.com/NOVITA1116/items/8e2990276236520fad90)
