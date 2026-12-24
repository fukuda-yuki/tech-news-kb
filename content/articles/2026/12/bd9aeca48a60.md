---
title: "オンデマンド・シークレットスキャン、VS Code Chat に拡大"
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
digest_title: "シークレットスキャン、2027/1/29から既定で実行・AIクレジット消費"
status: "変更"
priority: "high"
digest_summary: "VS Code Chat の /security-review でもシークレットスキャンが使えるようになった（プレビュー）。2027 年 1 月 29 日からは既定で実行され、1 回あたり 2〜10 AI クレジットを消費する。"
deadline: "2027-01-29"
availability: "Secret Protection AI Credits を消費（1 回 2〜10 クレジット、約 $0.02〜$0.10）"
priority_reason: "何もしなくても既定で動き、クレジット消費が増える"
products: ["Copilot", "Application Security"]
---

オンデマンドのシークレットスキャンが、VS Code Chat の Copilot ハーネスセッションにも対応した。VS Code 1.149 のパブリックプレビューでは、/security-review がパスワードなど形式の決まっていない認証情報を検出できる。設定を有効にすると利用でき、組織側でプレビュー機能の許可が必要になる。2027 年 1 月 29 日からは GA となり、security-review の実行時に既定で動くようになる。スキャン対象は履歴ではなく変更部分で、その消費は Secret Protection AI Credits で計算される。

<!--more-->

## 要点

- VS Code Chat の /security-review で、形式のない認証情報（パスワードなど）も検出できるようになった（プレビュー）
- 2027 年 1 月 29 日からは既定で実行され、オプトインが不要になる
- 1 回のスキャンは概ね 2〜10 AI クレジット（約 $0.02〜$0.10）を消費する

[元記事を読む](https://blog.github.com/changelog/2026-12-15-on-demand-secret-scanning-expands-to-vs-code-chat/)
