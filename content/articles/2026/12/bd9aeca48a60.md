---
title: "VS Code Chat で、オンデマンドのシークレットスキャンに対応"
original_title: "On-demand secret scanning expands to VS Code Chat"
source_url: "https://blog.github.com/changelog/2026-12-15-on-demand-secret-scanning-expands-to-vs-code-chat/"
feed_id: "github-changelog"
date: 2026-12-16T11:12:13+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["新機能・アップデート"]
technologies: ["GitHub Copilot", "VS Code", "セキュリティ全般"]
sources: ["GitHub Changelog"]
model: "claude-haiku-5-5"
digest: "releases"
digest_title: "2027/1/29 から security-review でシークレットスキャンが既定実行に"
status: "変更"
priority: "high"
digest_summary: "VS Code Chat の Copilot ハーネスセッションでも、オンデマンドのシークレットスキャンが使えるようになった。2027 年 1 月 29 日から既定で実行され、Secret Protection AI Credits を消費する。"
deadline: "2027-01-29"
availability: "Secret Protection AI Credits を消費（1 回あたり目安 2〜10 クレジット、約 $0.02〜$0.10）。Lite レビューでは実行されない"
priority_reason: "期日から既定実行され、操作なしで課金が発生"
products: ["Copilot", "Application Security"]
---

オンデマンドのシークレットスキャンが、Copilot CLI や Copilot app などに続いて VS Code Chat の Copilot ハーネスセッションでも使えるようになった。VS Code 1.149 のパブリックプレビューでは、/security-review コマンドが専用の検出モデルで、パスワードのような決まった形式を持たない認証情報を見つけられる。設定で有効にするとプレビューとして試せるが、組織でプレビュー機能の許可が必要になる。2027 年 1 月 29 日からは GA となり、security-review を依頼すると既定で実行される。

<!--more-->

## 要点

- 2027 年 1 月 29 日から、security-review の依頼時にシークレットスキャンが既定で実行される
- スキャンは変更箇所だけが対象で、リポジトリの履歴は対象にならない
- スキャンには Secret Protection AI Credits が消費され、1 回あたりの目安は 2〜10 クレジット（約 $0.02〜$0.10）

[元記事を読む](https://blog.github.com/changelog/2026-12-15-on-demand-secret-scanning-expands-to-vs-code-chat/)
