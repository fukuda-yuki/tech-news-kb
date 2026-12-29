---
title: "大容量バイナリを Git LFS で Amazon S3 に退避すると、GitLab サーバーの負荷はどう変わるか"
original_title: "大容量バイナリを Git LFS で Amazon S3 に退避すると、GitLab サーバーの負荷はどう変わるか - サーバーワークスエンジニアブログ"
source_url: "https://blog.serverworks.co.jp/gitlab-lfs-s3-clone-load"
feed_id: "hatena-it"
date: 2026-12-28T22:08:40+09:00
collected_at: 2026-12-29T12:28:35+09:00
categories: ["解説・考察"]
technologies: ["GitHub（全般）", "Azure", "AI エージェント"]
sources: ["はてなブックマーク IT"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "クラウド・インフラ"
level: "normal"
about: "GitLab で大容量バイナリを Git LFS と Amazon S3 に退避した場合の負荷変化"
digest_summary: "GitLab を EC2 で動かし、1GiB のバイナリを LFS で S3 に置く構成と、置かない構成を同時 git clone で比べた。LFS ありでは GitLab からの送信量が 12GB 超から 0.2MiB 程度になり、同時 16 の clone 時間は 375 秒から 100 秒に短縮した。既存リポジトリを移行しても同様の改善が見られたが、履歴書き換えで利用者の再 clone が必要になる。小規模・単一ノードの検証なので、本番での効果は別途確認が要る。"
priority_reason: "クラウド運用の具体的な検証で数字もあるため"
site_name: "blog.serverworks.co.jp"
reactions: "ブックマーク 4"
---

GitLab を Amazon EC2 でセルフホストし、1GiB の大容量バイナリを Git LFS 経由で Amazon S3 に置いた場合の負荷を検証した記事である。LFS なしとありの 2 台の GitLab を同時 git clone で比べ、LFS ありでは GitLab からのデータ送信がほぼなくなった。同時 16 の clone 時間は 375 秒から 100 秒に短縮し、CPU 使用率も約 10% に下がった。既存リポジトリを移行した場合も同様の効果が出たとしている。ただし単一ノードの小規模構成での結果であり、本番構成では条件が変わる点に注意が必要である。

<!--more-->

## 要点

- LFS ありではバイナリが Amazon S3 から直接配信され、GitLab サーバーのデータ送信量がほぼゼロになった
- 同時 16 の git clone で、clone 時間の p50 が 375 秒から 100 秒に、CPU 平均が約 21% から 10% に改善した
- 履歴書き換えを伴う移行では SHA が変わるため、利用者への再 clone と Git LFS のインストール周知が必要になる

[元記事を読む](https://blog.serverworks.co.jp/gitlab-lfs-s3-clone-load)
