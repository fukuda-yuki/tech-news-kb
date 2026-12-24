---
title: "Claude Codeに設計書を渡すだけでは足りなかった 〜実装・レビュー・テストで気づいたAIへの伝え方〜"
original_title: "Claude Codeに設計書を渡すだけでは足りなかった 〜実装・レビュー・テストで気づいたAIへの伝え方〜"
source_url: "https://qiita.com/hotaru_sinrei/items/aac8be1421a1a7bbfdf8"
feed_id: "qiita-trend"
date: 2026-12-22T08:37:00+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["Claude"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "Claude Code"
level: "normal"
about: "Claude Codeへの依頼の書き方とレビュー・テストで確認すべき点"
digest_summary: "Claude Codeに設計書を渡しても、既存の共通メソッドを使うべきかは伝わらず、似た処理が重複して作られることがあった。筆者は参考実装を指定し、なぜそれを参考にするのかまで依頼文に書くようにしている。Javaのサンプルでは、旧方式の変換処理は新しいステータスに対応せず、共通の定義を参照すると表示が一致することを確認した。さらにレビューでは呼び出し元の行組み立てまで追う必要があり、テストの期待値には共通メソッドを使わず仕様の文言を直接書くべきだと結論づけている。"
priority_reason: "Claude Code活用の具体例と検証が揃う"
site_name: "Qiita"
reactions: "いいね 19・ストック 1"
---

Claude Codeに実装を頼んだところ、既存の共通メソッドと似た処理が重複して作られていた。筆者は参考にすべき実装を指定し、さらに「なぜその実装を参考にするのか」の理由も依頼に添えるようにした。ギフトショップの注文一覧を例に、ステータス追加時にどこを直すかをJavaサンプルで検証している。レビューでは呼び出し元まで値の受け渡しを追うこと、テストの期待値には共通メソッドを使わないことも示している。

<!--more-->

## 要点

- 参考にしてほしい実装は、場所だけでなく選んだ理由まで依頼に書く
- レビューでは変換メソッドのテストが通っても、呼び出し元で値が渡っているかを確認する
- テストの期待値に実装と同じメソッドを使うと、誤りも一緒に通ってしまう

[元記事を読む](https://qiita.com/hotaru_sinrei/items/aac8be1421a1a7bbfdf8)
