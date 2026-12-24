---
title: "DevelopersIO 2026 知識の地図を描く ─ オントロジーとは何か？"
original_title: "DevelopersIO 2026 知識の地図を描く ─ オントロジーとは何か？"
source_url: "https://speakerdeck.com/ishikawa_satoru/developersio-2026-chishiki-no-chizu-o-egaku-toha-nani-ka"
feed_id: "hatena-speakerdeck"
date: 2026-12-16T10:31:40+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["AI エージェント", "LLM・生成 AI", "Microsoft Foundry"]
sources: ["Speaker Deck"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "データ・分析"
level: "normal"
about: "AIに業務データの意味を伝えるためのオントロジーの考え方と、その構築経験を紹介する講演資料"
digest_summary: "AIが生成したSQLはエラーなく動いたが、社内規程の売上定義（shipped受注のみ）がテーブルに書かれていなかったため、地域別売上が正解より約30%多く出た。筆者はこの不足を補う層としてオントロジーを位置づけ、カタログ・セマンティックレイヤー・ナレッジグラフとの違いを整理している。オントロジーはクラス・プロパティ・公理・推論で業務概念と規則を記述するもので、AWS Context Ontology Acceleratorで実際に構築した結果も示される。"
priority_reason: "AIへの業務意味付けを具体的な誤答例で示す解説"
site_name: "Speaker Deck"
reactions: "ブックマーク 11"
---

AIエージェントに業務上正しい判断をさせるには、データと業務用語の間にある意味を機械可読なモデルとして描く必要があると説く講演資料。検証では、社内規程の「売上高は出荷済み受注のみ」という定義がテーブルに書かれていなかったため、AIが全状態を合計して地域別売上を約30%過大に出していた。筆者はカタログ、セマンティックレイヤー、ナレッジグラフ、オントロジーの4層を比べ、業務概念・関係・ルールを書くオントロジーがその不足を埋めると整理している。AWS Context Ontology Acceleratorを実際に動かした経験も交えて紹介している。

<!--more-->

## 要点

- AIが正しいSQLを書いても、売上の定義が無いため業務上誤った数字が出ることがある
- データ項目と業務用語の対応（売上高＝shipped受注のtotal_amount合計）を機械可読な形で書く必要がある
- カタログ・セマンティックレイヤー・ナレッジグラフの下に、概念・関係・ルールを書くオントロジーの層を置く

[元記事を読む](https://speakerdeck.com/ishikawa_satoru/developersio-2026-chishiki-no-chizu-o-egaku-toha-nani-ka)
