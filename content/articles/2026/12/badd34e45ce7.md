---
title: "本当にあなたのアプリケーションに DPoP 認証方式は必要ですか？"
original_title: "本当にあなたのアプリケーションに DPoP 認証方式は必要ですか？"
source_url: "https://zenn.dev/yumemi_inc/articles/do-you-really-need-dpop"
feed_id: "zenn-trend"
date: 2026-12-22T07:56:18+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["GitHub（全般）"]
sources: ["Zenn"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "セキュリティ"
level: "normal"
about: "SPA で IdP のトークンを使う際に DPoP を導入する価値を Bearer・DPoP・BFF で比較する記事"
digest_summary: "DPoP は鍵に紐付けたアクセストークンを、盗まれても Proof を作れなければ使えないようにする仕組みである。ただし XSS が動いている間は同じページ内で署名できるため、なりすましは防げない。リフレッシュトークンは RFC 9449 で鍵への紐付けが MUST だが、アクセストークンは Bearer のままだと RFC 9700 の推奨に従わない。記事は、XSS 対策がどの構成でも必須であり、導入の判断は API 側の Proof 検証と nonce の要否で行うべきだと結論づけている。"
priority_reason: "セキュリティ設計の判断材料として具体的で有用"
site_name: "Zenn"
reactions: "いいね 85"
---

SPA が IdP のトークンを直接扱う構成で DPoP を導入すると何が防げるかを、Bearer・DPoP・BFF の 3 構成を比べて検討している。DPoP はトークン単体の盗難には効くが、XSS で注入されたスクリプトによる Proof の作成や利用は防げない。nonce は作り溜め攻撃への対策として有効だが、必須ではなく IdP と自前 API の両方で要求する必要がある。導入の手間に見合うかは、XSS 対策の状況と API 側の検証体制で判断すべきだと結論づけている。

<!--more-->

## 要点

- DPoP はアクセストークンが盗まれても鍵がなければ使えないが、XSS で注入されたスクリプトによる不正な API 呼び出しは防げない
- nonce は未来の時刻の Proof を作り溜める攻撃への対策で、IdP と自前 API の両方で要求する必要がある
- API 側で Proof を検証しないと DPoP のトークンも Bearer と同様に通ってしまうため、導入には API 側の実装が必須

[元記事を読む](https://zenn.dev/yumemi_inc/articles/do-you-really-need-dpop)
