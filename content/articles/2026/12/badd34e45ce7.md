---
title: "本当にあなたのアプリケーションに DPoP 認証方式は必要ですか？"
original_title: "本当にあなたのアプリケーションに DPoP 認証方式は必要ですか？"
source_url: "https://zenn.dev/yumemi_inc/articles/do-you-really-need-dpop"
feed_id: "zenn-trend"
date: 2026-12-22T07:56:18+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["AI エージェント", "OpenAI"]
sources: ["Zenn"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "セキュリティ"
level: "pick"
about: "IdP を使う SPA で DPoP を導入する価値を、Bearer・DPoP・BFF の 3 構成で比較する記事"
digest_summary: "DPoP はクライアントが鍵ペアで署名した Proof を付けてトークンを鍵に紐付ける仕組みで、トークンだけが盗まれた場合は使えなくできる。一方、XSS で注入されたスクリプトは extractable: false の鍵でも crypto.subtle.sign を呼んで Proof を作れるため、どの構成でも防げない。結論として、XSS 対策は全構成で必須であり、DPoP の導入は API 側の検証と異常系テストまで含めて判断すべきだとしている。"
priority_reason: "セキュリティ設計として具体的な比較と根拠があるため"
site_name: "Zenn"
reactions: "いいね 85"
---

IdP を使う SPA で DPoP を有効にしたときに得られる効果を、Bearer・DPoP・BFF の 3 構成を比べて検討した記事である。DPoP はトークンだけが盗まれた場合には有効だが、XSS で注入されたスクリプトは同じページ内で署名を呼び出せるため防げない。そのため XSS 対策はどの構成でも必要になると結論づけている。API 側の Proof 検証を入れ忘れると DPoP が Bearer と同じように通ってしまう点や、nonce は任意オプションでありリソースサーバー側でも要求する必要がある点も具体的に扱っている。

<!--more-->

## 要点

- DPoP はアクセストークンだけが漏れた場合に使えなくするが、XSS で注入されたスクリプトによる操作は防げない
- API 側で Proof を検証しなければ DPoP のトークンも Bearer と同じように通ってしまう
- nonce で Proof の作り溜めを抑えるには、IdP だけでなく自分たちの API でも nonce を要求する必要がある

[元記事を読む](https://zenn.dev/yumemi_inc/articles/do-you-really-need-dpop)
