---
title: "AIに任せたら逆に開発が苦しくなったので、伴走してもらうことにした"
original_title: "AIに任せたら逆に開発が苦しくなったので、伴走してもらうことにした"
source_url: "https://qiita.com/moyomoyomoyo/items/b69d29207b13c49df013"
feed_id: "qiita-trend"
date: 2026-12-29T18:06:39+09:00
collected_at: 2026-12-30T10:46:04+09:00
categories: ["事例・ベストプラクティス"]
technologies: ["GitHub Copilot", "AI エージェント"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "AI を使った開発"
level: "normal"
about: "AIエージェントに任せきりにせず、対話しながら伴走させる開発の進め方を試した経験談"
digest_summary: "Devinに実装を任せると、短時間でPRは作れるもののコードの中身を理解できず、レビューコメントの解釈と対応に時間がかかりマージが遅れた。筆者は不具合の調査からPR作成まで、事実と推測を分けて確認しながら進めるSkillを作り、手元のDevin CLIやCopilot CLIでも対話しながら作業するようにした。自身のPRのマージまでの平均時間は上期96.70時間、下期34.00時間で、約65%短縮した。ただし筆者は、レビュアーの貢献もあり効果を断定できないと述べている。"
priority_reason: "focus話題で、手順と数字の比較があるため"
site_name: "Qiita"
reactions: "いいね 2・ストック 0"
---

筆者はDevin Sessionにコードを丸ごと任せた結果、PRの中身を理解できず、レビュー指摘への対応に時間がかかってマージが遅れた。そこで不具合調査からPR作成まで対話しながら進めるSkillを作り、Devin CLIやCopilot CLIで手元でAIと確認しながら作業するようにした。AGENTS.mdにも守るべきルールを書いた。自身のPRのオープンからマージまでの平均時間は上期96.70時間から下期34.00時間へ短縮したが、筆者は他の要因もあると留保している。

<!--more-->

## 要点

- 作業を一括で任せると、PRの内容を理解できずレビュー対応が長引く
- 不具合の原因と修正方針を段階的に確認しながら進めるSkillを作った
- 平均マージ時間は上期96.70時間から下期34.00時間に減ったが、効果の断定は避けている

[元記事を読む](https://qiita.com/moyomoyomoyo/items/b69d29207b13c49df013)
