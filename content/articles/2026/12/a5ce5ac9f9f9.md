---
title: "モンスト DB の Aurora 移行奮闘記"
original_title: "モンスト DB の Aurora 移行奮闘記"
source_url: "https://zenn.dev/mixi/articles/3f3206091ff47f"
feed_id: "zenn-trend"
date: 2026-12-25T16:01:38+09:00
collected_at: 2026-12-26T09:53:09+09:00
categories: ["事例・ベストプラクティス"]
technologies: ["AI エージェント"]
sources: ["Zenn"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "データ・分析"
level: "normal"
about: "オンプレ MariaDB を AWS DMS で Aurora へ 4 回に分けて移行した記録"
digest_summary: "binlog replication と DMS Validation を組み合わせる案は、DMS の control schema の DDL に含まれる照合順序が MariaDB で解釈できず、レプリケーションが止まったため採用されなかった。FullLoad と CDC による DMS 一本化を選び、本番ではタイムアウト設定、isolation level、sql_mode の問題に順に対処した。Validation の timeout は根本的な解決に至らず、エラーの出たテーブルを reload し続けて乗り切った。"
priority_reason: "DB 移行の実例で、失敗と原因が具体的に書かれているため"
site_name: "Zenn"
reactions: "いいね 26"
---

モンストのオンプレミス MariaDB 群を、AWS DMS の FullLoad・CDC・Validation を使って 4 回のメンテナンスに分けて Aurora へ移行した記録。binlog replication 案は DMS の control schema が原因でレプリケーションが止まり、採用を見送った。本番では timeout 設定の不足、isolation level の違いによるデッドロック、id = 0 の採番ずれ、Validation の timeout などが起きたが、対策を重ねて全データベースの移行を完了した。データ消失や破損は確認されなかった。

<!--more-->

## 要点

- DMS の control schema の DDL が binlog replication で解釈できず、レプリケーションが停止した
- 本番では isolation level の不一致によるデッドロックや、id = 0 の採番ずれが発生した
- DMS の timeout 設定を推奨値に延ばし、Validation エラーは reload で切り抜けて移行を完了した

[元記事を読む](https://zenn.dev/mixi/articles/3f3206091ff47f)
