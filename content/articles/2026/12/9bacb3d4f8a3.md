---
title: "Package firewall が Python パッケージに対応"
original_title: "Package firewall now supports Python packages"
source_url: "https://blog.github.com/changelog/2026-12-14-package-firewall-now-supports-pypi-packages/"
feed_id: "github-changelog"
date: 2026-12-15T03:23:16+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["新機能・アップデート"]
technologies: ["GitHub（全般）", "セキュリティ全般", "Python"]
sources: ["GitHub Changelog"]
model: "claude-haiku-5-5"
digest: "releases"
digest_title: "Package firewall が Python（PyPI）パッケージに対応"
status: "プレビュー"
priority: "mid"
digest_summary: "package firewall で PyPI の Python パッケージもポリシー検査の対象になった。脆弱性やマルウェアのあるパッケージを取得時にブロックできる。"
deadline: ""
availability: "GitHub Enterprise Cloud。プレビュー期間中は無料"
priority_reason: "新しく使えるようになったプレビュー機能のため"
products: ["Supply Chain Security"]
---

GitHub の package firewall が、PyPI から取得する Python パッケージも企業のポリシーで検査するようになった。これまで npm にしか適用できなかった保護を Python の依存関係にも広げられる。パッケージマネージャーの接続先を企業の firewall エンドポイントに向けると、取得時に自動で検査され、ポリシー違反のものはブロックされる。現在は GitHub Enterprise Cloud でパブリックプレビューとして提供され、プレビュー期間中は無料で使える。

<!--more-->

## 要点

- PyPI の Python パッケージを、npm と同じく企業の firewall ポリシーで検査できるようになった
- マルウェアの報告があるもの、指定した深刻度以上の脆弱性があるもの、公開から一定期間内のものなどをブロックできる
- 現在はパブリックプレビューで、GitHub Enterprise Cloud（データレジデンシーを含む）が対象

[元記事を読む](https://blog.github.com/changelog/2026-12-14-package-firewall-now-supports-pypi-packages/)
