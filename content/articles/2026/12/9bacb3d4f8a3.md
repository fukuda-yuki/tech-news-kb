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
digest_summary: "package firewall が PyPI の Python パッケージも検査対象にした。マルウェアや脆弱性、公開から期間の浅いパッケージを条件に自動でブロックできる。"
deadline: ""
availability: "GitHub Enterprise Cloud。プレビュー期間中は無料"
priority_reason: "プレビューで任意利用のため、今は操作不要"
products: ["Supply Chain Security"]
---

GitHub の package firewall が、PyPI から取得する Python パッケージも企業のポリシーで検査するようになった。これまで npm にしか使えなかった保護が Python にも広がる。Python のパッケージマネージャーを企業の firewall エンドポイントに向けると、インストール前に全パッケージが検査される。既知のマルウェア、指定した重大度以上の脆弱性、公開からの最低期間、attestation のダウングレードを条件にブロックできる。現在はパブリックプレビューで、GitHub Enterprise Cloud で利用でき、プレビュー期間中は無料。

<!--more-->

## 要点

- PyPI の Python パッケージも package firewall の検査対象になった
- マルウェア、脆弱性の重大度、パッケージの公開からの期間などでブロックできる
- 現在はパブリックプレビューで、GitHub Enterprise Cloud のみ対象

[元記事を読む](https://blog.github.com/changelog/2026-12-14-package-firewall-now-supports-pypi-packages/)
