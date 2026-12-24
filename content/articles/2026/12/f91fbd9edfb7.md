---
title: "DevelopersIO 2026 知識の地図を描く ─ オントロジーとは何か？"
original_title: "DevelopersIO 2026 知識の地図を描く ─ オントロジーとは何か？"
source_url: "https://speakerdeck.com/ishikawa_satoru/developersio-2026-chishiki-no-chizu-o-egaku-toha-nani-ka"
feed_id: "hatena-speakerdeck"
date: 2026-12-16T10:31:40+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["解説・考察"]
technologies: ["AI エージェント", "Azure"]
sources: ["Speaker Deck"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "データ・分析"
level: "normal"
about: "AI に業務データの意味を伝えるオントロジーの役割と、カタログ等との違い"
digest_summary: "AI エージェントは、社内規程で「売上高は出荷済みの受注のみ」と定義されていても、テーブルにその条件がなければ全状態を合算してしまう。筆者は、人が頭の中で補っていた業務の意味をデータ側に書く必要があると述べる。カタログ、セマンティックレイヤー、ナレッジグラフ、オントロジーは書く内容が層ごとに異なり、オントロジーは概念・関係・制約を定義して推論に使える点が特徴だと整理する。AWS Context Ontology Accelerator を動かした結果も踏まえ、LLM・推論器・人の役割分担を示す。"
priority_reason: "AI 活用に関わるが実測の具体性は限定的"
site_name: "Speaker Deck"
reactions: "ブックマーク 11"
---

AI エージェントが業務上正しく判断するには、データと業務用語の間にある意味を機械可読な形で書く必要があると説明している。検証では「売上高は出荷済みのみ」という規程がデータに書かれていなかったため、AI が全状態を合算して実行エラーなしで誤った数字を返した。筆者はカタログ、セマンティックレイヤー、ナレッジグラフ、オントロジーの役割を比べ、オントロジーは概念・関係・ルールを定義する層だと整理している。AWS Context Ontology Accelerator を使った実践も交えて紹介するチョークトークのスライド資料。

<!--more-->

## 要点

- AI は規程で決まった業務定義（売上高は shipped のみ）をデータから読み取れず、誤った集計を返す
- カタログやセマンティックレイヤーでは補えない概念・関係・ルールを、オントロジーとして機械可読に書く必要がある
- オントロジーはクラス・プロパティ・公理で概念と制約を定義し、推論で検証できる点が他と異なる

[元記事を読む](https://speakerdeck.com/ishikawa_satoru/developersio-2026-chishiki-no-chizu-o-egaku-toha-nani-ka)
