---
title: "TypeScriptでRSSを取得する際の型エラーと res.text() による解決"
original_title: "「Error: Argument of type 'unknown' is not assignable to parameter of type 'string | Uint8Array<ArrayBufferLike>'.」の解決方法"
source_url: "https://qiita.com/keikeigo/items/51aacc434bd92ead7060"
feed_id: "qiita-trend"
date: 2026-12-27T10:12:43+09:00
collected_at: 2026-12-28T09:33:54+09:00
categories: ["解説・考察"]
technologies: ["TypeScript", "開発プロセス・DevOps"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "言語・フレームワーク・DB"
level: "brief"
about: "fetch で取得した RSS を fast-xml-parser に渡す際の型エラーの解消法"
digest_summary: ""
priority_reason: "一般的な修正の紹介で、中身が薄い"
site_name: "Qiita"
reactions: "いいね 3・ストック 0"
---

TypeScriptでRSSフィードを取得し fast-xml-parser でパースしようとしたところ、型エラーが発生した。原因は fetch のレスポンスを res.json() で受け取っていたことで、XML を JSON として扱おうとしていた点にあった。res.text() に変更すると文字列として受け取れ、エラーが解消した。XML や HTML を扱うときは res.text() を使うのが正しいという教訓がまとめられている。

<!--more-->

## 要点

- XML や HTML のレスポンスは res.json() ではなく res.text() で受け取る
- 型エラーの原因は、パーサーに unknown 型の値を渡していたこと
- fetch の後にどの形式で読むかは、取得するデータの種類で決める

[元記事を読む](https://qiita.com/keikeigo/items/51aacc434bd92ead7060)
