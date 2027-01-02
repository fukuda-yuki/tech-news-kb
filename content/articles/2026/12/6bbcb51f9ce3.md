---
title: "ALB・NLBの設計ガイド〜基本設計・詳細設計で決めることと各方式の違いを図解で整理する〜"
original_title: "ALB・NLBの設計ガイド〜基本設計・詳細設計で決めることと各方式の違いを図解で整理する〜 | DevelopersIO"
source_url: "https://dev.classmethod.jp/articles/202612-mitsuguchi-alb-nlb-architect-guide/"
feed_id: "hatena-it"
date: 2026-12-30T12:37:13+09:00
collected_at: 2027-01-02T10:49:15+09:00
categories: ["解説・考察"]
technologies: ["Azure"]
sources: ["はてなブックマーク IT"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "クラウド・インフラ"
level: "normal"
about: "AWSのALBとNLBを設計するときに決める項目と方式の違い"
digest_summary: "ALBとNLBの設計では、基本設計で種類・配置・負荷分散方式・クロスゾーン・暗号化の終端を決め、詳細設計でヘルスチェックやタイムアウトなどの数値を設定する流れになる。ALBは既定でラウンドロビンを使い、リクエストの重さにばらつきがあるなら最小未処理リクエストを選ぶとよいとされる。NLBは方式を選べずフローハッシュで決まる。ヘルスチェックの切り離し時間やKeep-Aliveとアイドルタイムアウトの大小関係は、既定値に頼らず書き出すことが勧められている。"
priority_reason: "AWS設計の実務情報として有用だが新規性は中程度"
site_name: "dev.classmethod.jp"
reactions: "ブックマーク 101"
---

ALBとNLBを設計するときに決めるべき項目を、基本設計と詳細設計に分けて整理した記事である。ALBはリクエスト単位、NLBは接続単位で振り分ける点が設計上の大きな違いとされる。負荷分散方式、クロスゾーン負荷分散、暗号化の終端について、選択肢ごとの向き不向きを比較している。ヘルスチェックやKeep-Alive、サブネットのIP数、NACLなどネットワーク設計との接点にも触れている。仕様は公式ドキュメントで確認した内容で、実機検証はしていない。

<!--more-->

## 要点

- ALBはリクエスト単位、NLBは接続単位で振り分けるため、設計時の前提が異なる
- ヘルスチェックの間隔としきい値から切り離しまでの時間を算出し、既定値のままにせず設計値として書き出す
- ターゲットのKeep-AliveはALBのアイドルタイムアウト60秒より長くする

[元記事を読む](https://dev.classmethod.jp/articles/202612-mitsuguchi-alb-nlb-architect-guide/)
