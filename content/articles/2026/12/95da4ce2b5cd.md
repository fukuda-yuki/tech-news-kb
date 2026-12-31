---
title: "Claude Codeのサブエージェントは白紙で始まると思っていたら、自分の発言まで届いていた"
original_title: "Claude Codeのサブエージェントは白紙で始まると思っていたら、自分の発言まで届いていた"
source_url: "https://qiita.com/parsetree/items/4bc6a4fe34365dc2180b"
feed_id: "qiita-trend"
date: 2026-12-30T07:10:48+09:00
collected_at: 2026-12-31T10:29:46+09:00
categories: ["セキュリティ"]
technologies: ["Claude", "AI エージェント"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "Claude Code"
level: "pick"
about: "Claude Codeのサブエージェントに、メインの会話の発言が届く条件と対策"
digest_summary: "auto mode でツールを多く持つサブエージェントを起動すると、人が打った文の写しが依頼文とは別に届くことを、記録と目印の実験で確かめている。届くのは起動時と再開時で、再開のたびに同じ文が重複して入り、写しの約4割を占めた。ツールを Read・Grep・Glob に限定するか、manual モードで始めると届かない。独立した目でレビューさせたい場合は、この条件を前提に頼み方を考える必要がある。"
priority_reason: "focus話題で、数字と再現実験が具体的"
site_name: "Qiita"
reactions: "いいね 3・ストック 0"
---

Claude Codeの auto mode で、Read・Grep・Glob 以外のツールも持つサブエージェントを起動すると、メインの会話に人が打った文の写しが届いていたという検証記事。Mac1台の記録では120本中107本に写しがあり、目印の言葉を打つ実験でも再現した。届くのは起動時と再開時で、再開のたびに同じ文が重複して入る。ツールを Read・Grep・Glob に絞るか、manual モードで始めると届かないという条件も示されている。

<!--more-->

## 要点

- auto mode で Read・Grep・Glob 以外のツールを持つサブエージェントには、メインの会話で打った文の写しが届くことがある
- サブエージェントを再開するたびに同じ文が重複して入り、写し全体の約4割を占めた
- ツールを Read・Grep・Glob だけに絞るか、manual モードで始めると届かない条件が確認された

[元記事を読む](https://qiita.com/parsetree/items/4bc6a4fe34365dc2180b)
