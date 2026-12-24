---
title: "リポジトリの AI Scan を週次で自動実行できる機能（パブリックプレビュー）"
original_title: "Weekly scheduled AI scans for repositories"
source_url: "https://blog.github.com/changelog/2026-12-16-code-scanning-automatic-triggers-for-full-repo-ai-scans-public-preview/"
feed_id: "github-changelog"
date: 2026-12-16T20:50:25+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["プレビュー・実験的機能"]
technologies: ["GitHub Advanced Security", "GitHub Actions"]
sources: ["GitHub Changelog"]
model: "claude-haiku-5-5"
digest: "releases"
digest_title: "リポジトリの AI Scan を週次で自動実行できる機能（プレビュー）"
status: "プレビュー"
priority: "mid"
digest_summary: "リポジトリのデフォルトブランチに対する AI Scan を、週次スケジュールで自動実行できるようになった。設定画面か REST API で有効にでき、各スキャンは Code Security AI クレジットと Actions の分を消費する。"
deadline: ""
availability: "GitHub Team と GitHub Enterprise Cloud で利用可能。各スキャンで Code Security AI クレジットと GitHub-hosted runner の Actions 分を消費する"
priority_reason: "プレビュー機能で、使うかはこちらが選べるため"
products: ["Application Security"]
---

リポジトリのデフォルトブランチに対する AI Scan を、週次のスケジュールで自動実行できるようになった。リポジトリ設定または REST API から有効にでき、初回の実行時刻は週内に分散される。2 回目以降は同じ曜日・時刻に実行される。手動で開始したスキャンはスケジュールを変えないが、手動スキャンが実行中のときは予定の週次スキャンがスキップされる。現在はパブリックプレビューで、GitHub Team と GitHub Enterprise Cloud が対象。

<!--more-->

## 要点

- リポジトリ設定または REST API の scheduled_repository_scan で週次スケジュールを有効・無効にできる
- 手動スキャンはスケジュールを変えないが、実行中だと予定の週次スキャンはスキップされる
- 各スキャンは Code Security AI クレジットと GitHub-hosted runner の Actions 分を消費する

[元記事を読む](https://blog.github.com/changelog/2026-12-16-code-scanning-automatic-triggers-for-full-repo-ai-scans-public-preview/)
