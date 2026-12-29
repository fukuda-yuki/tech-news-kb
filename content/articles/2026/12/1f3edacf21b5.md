---
title: "Cloudflare Workersの初回デプロイで「secrets cannot be set in advance」エラーが出たときの解決方法"
original_title: "「This Worker does not exist yet, so secrets cannot be set in advance with `cf workers secrets update」の解決方法"
source_url: "https://qiita.com/keikeigo/items/71dbd0cf21c521103522"
feed_id: "qiita-trend"
date: 2026-12-28T19:24:45+09:00
collected_at: 2026-12-29T12:28:35+09:00
categories: ["解説・考察"]
technologies: ["GitHub（全般）", "開発プロセス・DevOps"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "クラウド・インフラ"
level: "brief"
about: "Cloudflare Workersへの初回デプロイ時にシークレットが未設定と出るエラーの対処法"
digest_summary: ""
priority_reason: "短い対処メモで、一般的な内容にとどまる"
site_name: "Qiita"
reactions: "いいね 3・ストック 0"
---

LINE連携アプリをCloudflare Workersに初めてデプロイした際、LINE_CHANNEL_ACCESS_TOKENが未設定だとしてエラーになった事例を扱っている。新規Workerはまだ存在しないため、cf workers secrets updateではシークレットを事前に設定できないと表示される。解決策として、プロジェクトルートの.dev.varsに必要なシークレットを書き、cf deploy --secrets-file .dev.varsでデプロイする方法を示している。初回デプロイ時はシークレットをファイル経由で渡す必要があるという結論である。

<!--more-->

## 要点

- 新規Workerはまだ存在しないため、secrets updateでは事前にシークレットを設定できない
- プロジェクトルートの.dev.varsに SECRET_NAME=value の形式で必要な値を記述する
- pnpm exec cf deploy --secrets-file .dev.vars で初回デプロイすると解決する

[元記事を読む](https://qiita.com/keikeigo/items/71dbd0cf21c521103522)
