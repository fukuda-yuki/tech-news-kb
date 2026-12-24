---
title: "本当にあなたのアプリケーションに DPoP 認証方式は必要ですか？"
original_title: "本当にあなたのアプリケーションに DPoP 認証方式は必要ですか？"
source_url: "https://zenn.dev/yumemi_inc/articles/do-you-really-need-dpop"
feed_id: "zenn-trend"
date: 2026-12-22T07:56:18+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["OpenAI"]
sources: ["Zenn"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "セキュリティ"
level: "pick"
about: "IdP を使う SPA で DPoP を導入する価値を、3 つの認証構成で比べた考察"
digest_summary: "DPoP はクライアントが鍵ペアで Proof に署名し、アクセストークンを鍵に紐付けて持ち出しを無効化する仕組みである。WebCrypto の extractable false の鍵でも、XSS があれば同一ページで署名は呼び出せるため、この攻撃は防げない。Bearer 型、DPoP、BFF を比べると、BFF がトークンをブラウザに置かない点で最も強い。DPoP を選ぶなら API 側の検証と nonce の運用まで含めて判断する必要がある。"
priority_reason: "focus 外だが、セキュリティ設計の判断材料として具体的"
site_name: "Zenn"
reactions: "いいね 87"
---

IdP を使う SPA で DPoP を有効にすると何がどれだけ良くなるかを、Bearer 型、DPoP、BFF の 3 構成で比較している。DPoP は持ち出されたトークン単体の悪用を防ぐが、XSS による同一ページ内の署名操作は防げない。そのため、API 側の Proof 検証と nonce 追従の手間が本当に見合うかを、攻撃シナリオごとに判断する材料を示している。BFF を置けるならトークンをブラウザに置かない構成が強いという結論に近い。

<!--more-->

## 要点

- DPoP は持ち出されたアクセストークンを鍵なしでは使えなくするが、XSS で注入されたスクリプトによる署名操作は防げない
- DPoP を有効にしても API 側で Proof を検証しなければ Bearer と同じように通ってしまう
- ブラウザでトークンを扱うなら BFF を置いてトークンをサーバー側に閉じるのが最も強い選択肢になる

[元記事を読む](https://zenn.dev/yumemi_inc/articles/do-you-really-need-dpop)
