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
topic: "AI を使った開発"
level: "normal"
about: "AIエージェントに業務の意味を伝えるオントロジーの考え方と役割"
digest_summary: "AIに業務データを正しく扱わせるには、テーブルの列だけでなく、売上高は出荷済み受注のみといった業務ルールを機械可読な形で書く必要があると述べている。検証では、SQLはエラーなく動いたが、status条件が抜けていたため地域別売上の一部が誤った。記事はカタログ、セマンティックレイヤー、ナレッジグラフ、オントロジーの書く内容を比べ、オントロジーは概念の定義と関係、制約を記述する点で異なると整理している。"
priority_reason: "AI業務データの意味付けを具体例で示す解説で、関心領域に該当"
site_name: "Speaker Deck"
reactions: "ブックマーク 11"
---

AIエージェントが業務上正しい判断をするには、データと業務用語の間にある意味を機械可読なモデルとして描く必要があると説く。検証環境では、SQLが正しく動いたのに売上高の定義（出荷済みのみ）が書かれていなかったため、地域別売上が約30%多く誤って出力された。記事は、カタログ、セマンティックレイヤー、ナレッジグラフ、オントロジーの役割を比べ、業務概念・関係・ルールをデータ項目に対応付けて書くことの重要性を示している。AWS Context Ontology Acceleratorを実際に動かした経験をもとにしたチョークトークの資料である。

<!--more-->

## 要点

- AIに業務用語の意味が伝わらないと、SQLが正しく動いても業務上誤った数字が返る
- オントロジーはクラス・プロパティ・公理で概念・関係・ルールを機械可読に書く仕組みで、カタログやナレッジグラフとは書く内容が異なる
- AWS Context Ontology Acceleratorを使うと、データ項目と業務ルールの対応を検証できる

[元記事を読む](https://speakerdeck.com/ishikawa_satoru/developersio-2026-chishiki-no-chizu-o-egaku-toha-nani-ka)
