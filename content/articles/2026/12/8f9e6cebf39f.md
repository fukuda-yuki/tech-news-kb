---
title: "リポジトリの週次スケジュール AI スキャン"
original_title: "Weekly scheduled AI scans for repositories"
source_url: "https://blog.github.com/changelog/2026-12-16-code-scanning-automatic-triggers-for-full-repo-ai-scans-public-preview/"
feed_id: "github-changelog"
date: 2026-12-16T20:50:25+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["プレビュー・実験的機能"]
technologies: ["GitHub（全般）", "セキュリティ全般", "GitHub Actions"]
sources: ["GitHub Changelog"]
model: "claude-haiku-5-5"
digest: "releases"
digest_title: "リポジトリの AI スキャンを週次で自動実行できるように（プレビュー）"
status: "プレビュー"
priority: "mid"
digest_summary: "リポジトリの AI スキャンを毎週自動で実行するスケジュールを設定できるようになった。パブリックプレビューとして提供され、スキャンごとに Code Security AI クレジットと Actions 分を消費する。"
deadline: ""
availability: "GitHub Team および GitHub Enterprise Cloud で利用可能。スキャンごとに Code Security AI クレジットと GitHub-hosted runner の Actions 分を消費する"
priority_reason: "セキュリティのプレビューで、設定すれば済む機能"
products: ["Application Security"]
---

リポジトリの AI スキャンを毎週デフォルトブランチに対して自動実行できるようになった。リポジトリ設定または REST API で有効にでき、手動で開始する手間が省ける。初回のスキャンは週内に分散して実行されるため、すぐには走らないことがある。オンデマンドのスキャンを開始しても週次の予定は変わらず、重なった場合は週次側がスキップされる。現在はパブリックプレビューで、GitHub Team と GitHub Enterprise Cloud で利用できる。

<!--more-->

## 要点

- リポジトリ設定または REST API で週次の AI スキャンを有効にできる
- オンデマンドのスキャンを実行しても週次の予定は変わらない
- パブリックプレビュー中で、GitHub Enterprise Server では利用できない

[元記事を読む](https://blog.github.com/changelog/2026-12-16-code-scanning-automatic-triggers-for-full-repo-ai-scans-public-preview/)
