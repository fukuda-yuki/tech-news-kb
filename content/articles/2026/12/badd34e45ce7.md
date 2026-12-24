---
title: "本当にあなたのアプリケーションに DPoP 認証方式は必要ですか？"
original_title: "本当にあなたのアプリケーションに DPoP 認証方式は必要ですか？"
source_url: "https://zenn.dev/yumemi_inc/articles/do-you-really-need-dpop"
feed_id: "zenn-trend"
date: 2026-12-22T07:56:18+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["セキュリティ全般"]
sources: ["Zenn"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "セキュリティ"
level: "normal"
about: "SPA で IdP のトークンを守る DPoP を入れる価値と手間を比較する記事"
digest_summary: "DPoP はアクセストークンとリフレッシュトークンを鍵に紐付け、トークンだけ盗まれても使えないようにする。ただし XSS があれば、ページ内で鍵を使って署名を作られるため防げない。ローテーションだけの Bearer 構成と比べると盗難対策は強まるが、API 側の検証実装が必要になる。BFF を置けるならトークンをブラウザに置かない構成が最も強く、DPoP はそれができない場合の選択肢だと結論づけている。"
priority_reason: "具体的だが関心の高い話題の外"
site_name: "Zenn"
reactions: "いいね 85"
---

DPoP は、OAuth のトークンを鍵に紐付け、トークンだけが盗まれても使えないようにする仕組みである。記事は、IdP を使う SPA を Bearer 方式、DPoP 方式、BFF 方式の 3 つに分けて比べている。XSS があればページ内で鍵を使って署名を作られるため、DPoP でも防げないことを示している。DPoP は API 側の検証実装も必要になるため、導入の手間と防げる攻撃を見比べて判断すべきだと論じている。

<!--more-->

## 要点

- DPoP はトークンを鍵に紐付けるため、トークンだけ盗まれても使えない
- XSS があれば同じページ内で署名を作られるので、DPoP でも防げない
- DPoP を効かせるには、自分たちの API 側で Proof の検証を実装する必要がある

[元記事を読む](https://zenn.dev/yumemi_inc/articles/do-you-really-need-dpop)
