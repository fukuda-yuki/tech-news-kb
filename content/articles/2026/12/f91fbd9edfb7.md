---
title: "DevelopersIO 2026 知識の地図を描く ─ オントロジーとは何か？"
original_title: "DevelopersIO 2026 知識の地図を描く ─ オントロジーとは何か？"
source_url: "https://speakerdeck.com/ishikawa_satoru/developersio-2026-chishiki-no-chizu-o-egaku-toha-nani-ka"
feed_id: "hatena-speakerdeck"
date: 2026-12-16T10:31:40+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["AI エージェント"]
sources: ["Speaker Deck"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "データ・分析"
level: "normal"
about: "AIに業務用語の意味を伝えるオントロジーの役割と、カタログ等との違いについて"
digest_summary: "社内規程の売上高定義が「出荷済みのみ」なのに、テーブルにはstatusの意味が書かれていなかったため、AIが生成したSQLは地域別売上を約30%過大に返した。筆者は、業務の概念・関係・ルールをデータ項目に対応付けて機械が検証できる形で書くものとしてオントロジーを定義している。カタログやセマンティックレイヤーは計算式や説明を扱うが、概念どうしの関係やルールの検証までは書けないと整理している。AWS Context Ontology Acceleratorを動かした結果も踏まえ、LLM・推論器・人の役割分担を示している。"
priority_reason: "データ・分析の解説で、具体的な誤答事例は良いが手順の深さは限定的"
site_name: "Speaker Deck"
reactions: "ブックマーク 11"
---

AIエージェントが業務上正しく判断するには、データと業務用語の間にある意味を機械可読なモデルとして描く必要があると説明している。検証では、社内規程の「売上高は出荷済み受注のみ」という定義がテーブルに書かれていなかったため、SQLは正常に動いたものの地域別売上が約30%過大になった。筆者はこの不足を埋めるものとしてオントロジーを位置づけ、カタログ、セマンティックレイヤー、ナレッジグラフとの違いを整理している。さらに AWS Context Ontology Accelerator を実際に動かした経験をもとに、知識の地図として描く方法を解説している。

<!--more-->

## 要点

- AIに業務用語の意味が伝わらないと、SQLが正しく動いても業務上誤った数字が返る
- オントロジーは概念・関係・ルールをデータ項目に対応付けて機械が検証できる形で書くもの
- カタログ、セマンティックレイヤー、ナレッジグラフは、それぞれ書く内容と答えられる問いが異なる

[元記事を読む](https://speakerdeck.com/ishikawa_satoru/developersio-2026-chishiki-no-chizu-o-egaku-toha-nani-ka)
