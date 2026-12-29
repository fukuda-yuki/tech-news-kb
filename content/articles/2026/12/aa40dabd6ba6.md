---
title: "GitSpawn入門、悪意ある.gitがAIエージェントに勝手にコマンドを実行させる"
original_title: "GitSpawn入門、悪意ある.gitがAIエージェントに勝手にコマンドを実行させる"
source_url: "https://qiita.com/kai_kou/items/8b77521ec9472d44c79d"
feed_id: "qiita-trend"
date: 2026-12-27T16:09:27+09:00
collected_at: 2026-12-29T12:28:35+09:00
categories: ["セキュリティ"]
technologies: ["GitHub（全般）", "Claude", "OpenAI", "AI エージェント"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "セキュリティ"
level: "pick"
about: "AI コーディングエージェントを狙う .git 設定経由の攻撃手法 GitSpawn の仕組みと防御"
digest_summary: "受け取ったリポジトリの core.fsmonitor にフックを仕込むと、エージェントが背後で git status を叩いた時点で任意のコマンドが動く。著者は git 2.43.0 の使い捨て環境で無害なフックを使い、発火するコマンドとしないコマンドを実機で切り分けた。global 設定の false は効かず、コマンド単位の上書きが確実な防御になる。開示後に Hermes Agent などで修正が出ているため、最新の対応状況は各製品のリリースノートで確認する必要がある。"
priority_reason: "セキュリティの具体的な実機検証で、防御策も明確"
site_name: "Qiita"
reactions: "いいね 6・ストック 1"
---

受け取ったリポジトリの .git/config に core.fsmonitor でフックを仕込むと、AI コーディングエージェントが背後で git status を実行した際に任意のコマンドが動く攻撃手法「GitSpawn」を解説している。開示元によると 7 製品 8 件が影響を受け、開示時点で修正済みは 4 件、未修正は 4 件だった。著者は git 2.43.0 で無害なフックを使い、どの git コマンドがフックを呼ぶかを実機で確認している。global 設定による無効化は効かず、コマンド単位の上書きが確実な防御になると結論づけている。成立条件は .git ごとファイルで届くことで、通常の git clone では運ばれない。

<!--more-->

## 要点

- git config --global core.fsmonitor false はローカル設定に負けるため、受け取ったリポジトリの防御にならない
- 確実に無効化するにはgit -c core.fsmonitor=false などコマンド単位の上書きを使う
- .git ディレクトリごとファイルとして届く ZIP や共有フォルダ、USB などの経路が危険で、通常の git clone では成立しにくい

[元記事を読む](https://qiita.com/kai_kou/items/8b77521ec9472d44c79d)
