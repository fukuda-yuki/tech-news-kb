---
title: "Claude Codeに設計書を渡すだけでは足りなかった 〜実装・レビュー・テストで気づいたAIへの伝え方〜"
original_title: "Claude Codeに設計書を渡すだけでは足りなかった 〜実装・レビュー・テストで気づいたAIへの伝え方〜"
source_url: "https://qiita.com/hotaru_sinrei/items/aac8be1421a1a7bbfdf8"
feed_id: "qiita-trend"
date: 2026-12-22T08:37:00+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["Claude", "AI エージェント"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "Claude Code"
level: "normal"
about: "Claude Codeへの実装依頼で、参考実装と理由を伝える書き方を検証した話"
digest_summary: "Claude Codeに実装を頼むと、既存の共通メソッドを知らないまま似た処理を作られることがあった。筆者は注文詳細の enum を参考にさせたいという理由まで依頼文に書いた。ステータス04を一覧と詳細で比べると、一覧の switch には case がなく不明になる例が示された。テストでは、共通メソッドを期待値に使うと誤った定義も検出できないため、設計書の値を直接書くべきだと結論づけている。"
priority_reason: "Claude Code活用の具体例だが、依頼文の工夫が中心"
site_name: "Qiita"
reactions: "いいね 19・ストック 1"
---

Claude Codeに実装を頼んだところ、既存の共通メソッドと似た処理が重複して作られた経験をもとに、依頼文の書き方を見直した記事である。参考にしてほしい実装だけでなく、その理由も依頼に含めると、差分の確認観点も明確になると述べる。注文ステータスの表示名を例に、一覧と詳細で変換方法が異なる場合の影響を示す。レビューでは値の受け渡しまで追わせること、テストの期待値には共通メソッドを使わないことも具体的に説明している。

<!--more-->

## 要点

- 参考にする既存実装は、名前の近さではなく仕様の正しい側を具体的に指定する
- 依頼文には参考にする理由を添え、後の差分レビューの観点にする
- テストの期待値には実装と同じ共通メソッドを使わず、設計書の値を直接書く

[元記事を読む](https://qiita.com/hotaru_sinrei/items/aac8be1421a1a7bbfdf8)
