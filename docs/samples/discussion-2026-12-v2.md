> **これは見本の 2 版目です**（2026-12-24 作成）。1 版目との違い：「要対応」をやめて 高・中・低 の 3 つにした／低にも要約を付けた／週ごとに区切った。

- 対象: 2026-12-01 〜 12-24 に公開された GitHub Changelog 85 件（高 12 ／ 中 54 ／ 低 19）
- 新しい週が上。週の中は 高 → 中 → 低、それぞれ新しい順
- 日付は記事の公開日（日本時間）。`期日` は変更の実施日や対応の期限

## 12/21 〜 12/24（8 件：高 0・中 6・低 2）

### 🟡 中

- **12/24** [CrowdStrike と GoDaddy を検出、7 種を既定でブロック](https://blog.github.com/changelog/2026-12-23-secret-scanning-adds-crowdstrike-and-godaddy-detectors/) `改善` `Application Security`
  <br>CrowdStrike と GoDaddy のシークレットを検出するようになった。Buildkite、Cloudflare、Docker など 7 種は push protection が既定でブロックする。<br>利用条件: 公開リポジトリは無料。組織所有の private / internal リポジトリは GitHub Secret Protection が必要。
- **12/23** [Confluent の API シークレットを検出、既定でブロック](https://blog.github.com/changelog/2026-12-22-secret-scanning-adds-a-detector-for-confluent/) `改善` `Application Security`
  <br>Confluent Cloud API のシークレットを検出するようになり、push protection が既定でブロックするようになった。公開リポジトリは無料で使える。<br>利用条件: 公開リポジトリは無料。組織所有の private / internal リポジトリは GitHub Secret Protection が必要。
- **12/23** [公開監視に汎用パターンのアラートを追加](https://blog.github.com/changelog/2026-12-22-public-monitoring-adds-alerts-for-generic-patterns/) `改善` `Application Security`
  <br>公開監視で、秘密鍵や DB 接続文字列などプロバイダに属さない秘密情報のアラートが表示されるようになった。過去に検出されたものも含めて件数が増える。<br>利用条件: GitHub Enterprise Cloud で、GitHub Secret Protection または GitHub Advanced Security があれば追加費用なし。
- **12/22** [github.com の通知メールの不具合を修正](https://blog.github.com/changelog/2026-12-21-email-notification-fixes-on-github-com/) `改善` `Community Engagement`
  <br>通知メールの Cc ヘッダーと Pull Request pushes の設定を直した。ラベル名などに絵文字や accent 付き文字があるとメールが届かない問題も直した。
- **12/22** [Issue のタイムラインプレビューを既定でオンに](https://blog.github.com/changelog/2026-12-21-issue-timeline-preview-on-by-default-and-draft-issue-status/) `改善` `Projects and Issues`
  <br>Issue のタイムラインプレビューが既定でオンになり、コメントと主な更新が見やすくなった。ドラフト Issue のステータスと PR のマージ状態もボードに加わった。<br>利用条件: 全プランの github.com で1週間程度かけて順次展開される。
- **12/21** [SARIF 処理の完了を知らせる code scanning webhook](https://blog.github.com/changelog/2026-12-21-new-webhook-event-for-sarif-processing-completion/) `プレビュー` `Application Security`
  <br>code_scanning_analysis webhook で、SARIF のアップロード処理が成功か失敗かを通知で受け取れるようになった。API を定期的に確認しなくてよくなる。<br>利用条件: github.com でパブリックプレビュー。

### ⚪ 低

- **12/22** [Claude Opus 5.6 と Sonnet 5.6 が Copilot で GA](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/) `モデル` `Copilot`
  <br>利用条件: Opus 5.6 は Pro+ 以上、Sonnet 5.6 は Pro 以上で利用可能。Opus 5.6 は既定でデータ保持が必要で、ZDR は一部の Enterprise のみ対象。
- **12/21** [GPT-Ada が GitHub Copilot で限定プレビュー](https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/) `モデル` `Copilot`
  <br>利用条件: 限定プレビュー。対象の Copilot Business / Enterprise 組織だけが、GitHub の担当者を通じて利用を申請できる。

## 12/14 〜 12/20（36 件：高 3・中 22・低 11）

### 🔴 高

- **12/19** [GitHub Apps が Actions の OIDC で認証可能に](https://blog.github.com/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/) `プレビュー` `Actions`
  <br>Actions ワークフローの OIDC トークンを GitHub App の認証情報として使え、秘密鍵を Actions secrets に保存しなくてよくなった。移行後は既存の秘密鍵を削除する。<br>利用条件: パブリックプレビュー。組織所有の private GitHub App と、同じ組織のワークフローだけが対象。
- **12/16** [VS Code Chat の /security-review で秘密情報スキャンが利用可能に](https://blog.github.com/changelog/2026-12-15-on-demand-secret-scanning-expands-to-vs-code-chat/) `変更` `Copilot` ／ 期日 **2027-01-29**
  <br>VS Code Chat の /security-review でも秘密情報スキャンが使えるようになった。2027-01-29 からは既定で実行され、Secret Protection AI クレジットを消費する。<br>利用条件: Secret Protection AI クレジットを消費（1 回 2〜10 クレジット程度の見積もり）。現時点では組織でプレビュー機能の許可が必要。
- **12/16** [Copilot コードレビューの Adaptive・Max・各スキャンが GA、既定も変更](https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/) `GA` `Copilot` ／ 期日 **2027-01-14**
  <br>Adaptive、Max、秘密情報・依存関係・ライセンスの各スキャンが GA になった。2027-01-14 から既定が Adaptive に変わり、Max が選ばれると AI クレジット消費が増える。<br>利用条件: 各スキャンは AI クレジットを消費。Max は 1 回あたり目安 10 USD。

### 🟡 中

- **12/18** [AI Scan に弱い暗号と古い暗号の検出を追加](https://blog.github.com/changelog/2026-12-18-ai-scan-support-for-cryptographic-strength-and-pqc-migration-alerts-public-previ/) `プレビュー` `Application Security`
  <br>AI Scan が、弱い暗号や耐量子暗号への移行で見直すべき古い暗号の使われ方を検出し、code scanning のアラートとして出すようになった。<br>利用条件: 公開リポジトリ、または GitHub Code Security / GitHub Advanced Security を持つ組織のリポジトリで利用可能。Copilot ライセンスは不要だが、スキャンごとに Code Security AI クレジットと Actions 分を消費する。
- **12/18** [GitHub Mobile の Copilot を別ポリシーで制御](https://blog.github.com/changelog/2026-12-18-standalone-policy-for-copilot-in-github-mobile-ga/) `GA` `Copilot`
  <br>Copilot in GitHub Mobile を github.com とは別に制御できるエンタープライズ設定が追加された。既定では親の Copilot in the cloud ポリシーの値を引き継ぐ。<br>利用条件: Copilot Business / Enterprise の管理者向け。AI controls の Copilot in the cloud 配下にある。
- **12/18** [利用メトリクス API に Copilot app のバージョン情報を追加](https://blog.github.com/changelog/2026-12-17-copilot-app-versions-now-available-in-the-usage-metrics-api-ga/) `改善` `Copilot`
  <br>利用メトリクス API のユーザー別レポートに、最後に確認された Copilot app のバージョンが項目として追加された。既存の項目は変わらない。<br>利用条件: Enterprise 所有者、課金管理者、組織所有者などが閲覧可能。利用メトリクスのポリシーを有効にする必要がある。
- **12/18** [GitHub MCP server に Code Quality 検出結果の一覧ツール](https://blog.github.com/changelog/2026-12-17-list-github-code-quality-findings-with-the-github-mcp-server/) `改善` `Application Security`
  <br>GitHub MCP server に list_code_quality_findings ツールが追加され、AI エージェントがリポジトリの Code Quality 検出結果を一覧・並べ替えできるようになった。<br>利用条件: GitHub Team と GitHub Enterprise Cloud で利用可能。Code Quality の有効化が必要。
- **12/18** [PR の Overview ページで失敗チェックを再実行可能に](https://blog.github.com/changelog/2026-12-17-pull-request-overview-page-improvements-public-preview/) `プレビュー` `Collaboration Tools`
  <br>新しい Pull request の Overview ページで、失敗した Actions のジョブを画面から再実行できるようになった。レビューの却下や説明の編集履歴も見やすくなった。<br>利用条件: パブリックプレビュー。GitHub Free、Team、Enterprise で利用可能。
- **12/18** [Copilot cloud で dotfiles の個人設定を同期](https://blog.github.com/changelog/2026-12-17-sync-your-copilot-customizations-to-the-cloud-with-dotfiles/) `GA` `Copilot`
  <br>個人用のスキル、カスタムエージェント、カスタム指示を dotfiles リポジトリに置くと、Copilot cloud のセッションでも使えるようになった。github.com と GitHub Mobile で共通に使える。<br>利用条件: github.com と GitHub Enterprise Cloud で利用可能。
- **12/18** [シークレットリスク評価に公開監視の漏えい件数を表示](https://blog.github.com/changelog/2026-12-17-secret-risk-assessments-show-enterprise-public-leaks/) `改善` `Application Security`
  <br>Secret Protection を契約していなくても、シークレットリスク評価で公開監視による漏えい件数が見られるようになった。公開監視のデータは Enterprise 管理者だけが見られる。<br>利用条件: GitHub Enterprise Cloud 向けに GA。公開監視のデータは Enterprise レベルの権限が必要。
- **12/17** [GitHub CLI は新規サインインで期限付きトークンを既定に](https://blog.github.com/changelog/2026-12-16-github-cli-expiring-tokens-by-default-for-new-logins-ga/) `変更` `Application Security`
  <br>gh 2.108 以降、新規サインインは期限付きトークンが既定になる。既存の認証は変わらず、切り替えには再ログインが必要。
- **12/17** [GHEC のエンタープライズチームの上限が 15,000 人に](https://blog.github.com/changelog/2026-12-16-enterprise-teams-now-support-up-to-15000-members/) `改善` `Enterprise Management Tools`
  <br>GitHub Enterprise Cloud のエンタープライズチームの既定上限が 5,000 人から 15,000 人に増えた。特別な申請は不要で、組織の割り当ては最大 1,000 のまま。
- **12/17** [コードスキャンのアラートを REST API で Agentic Autofix に割り当て](https://blog.github.com/changelog/2026-12-16-assign-code-scanning-alerts-to-agentic-autofix-with-github-rest-api/) `GA` `Application Security`
  <br>REST API で、同じリポジトリのコードスキャンのアラートを最大 25 件まで、Copilot の Agentic Autofix セッションにまとめて割り当てられるようになった。<br>利用条件: GitHub Code Security または GitHub Advanced Security の契約が必要（GHEC）。GHES は対象外。
- **12/17** [Copilot app で MCP Apps が使えるように（プレビュー）](https://blog.github.com/changelog/2026-12-16-mcp-apps-in-ghcp-app-public-preview/) `プレビュー` `Copilot`
  <br>Copilot app で、MCP サーバーが返す対話型のアプリ（グラフ、ダッシュボード、フォームなど）を会話内や側パネルで操作できるようになった。
- **12/17** [GEI の移行で新しい IP 範囲 6 件の許可が必要に](https://blog.github.com/changelog/2026-12-16-adding-new-github-enterprise-importer-gei-ip-ranges-to-support-gc-cus-02-traffic/) `変更` `Enterprise Management Tools` ／ 期日 **2027-01-15**
  <br>GitHub Enterprise Importer の移行で、許可リストに新しい IP 範囲 6 件を追加する必要がある。2027-01-15 から必須になり、古い範囲は後で廃止される。
- **12/16** [AI Scan for repositories を週次で自動実行可能に（プレビュー）](https://blog.github.com/changelog/2026-12-16-code-scanning-automatic-triggers-for-full-repo-ai-scans-public-preview/) `プレビュー` `Application Security`
  <br>リポジトリの AI Scan を既定ブランチに対して週 1 回自動で実行できるようになった。設定画面か REST API で有効にする。<br>利用条件: 公開プレビュー。Team と GHEC で利用可。各スキャンは Code Security AI クレジットと Actions 分を消費。
- **12/16** [クラウドセッションで Copilot がコンピュータ操作に対応](https://blog.github.com/changelog/2026-12-15-github-copilot-computer-use-available-on-linux-and-in-the-cloud-select-an-option/) `GA` `Copilot`
  <br>Copilot がクラウドのサンドボックスでデスクトップアプリやブラウザを操作し、アプリの実行やテストを行えるようになった。操作の画面やビデオも共有できる。<br>利用条件: Copilot app、VS Code、github.com、GitHub Mobile のクラウドセッションで使える。
- **12/16** [PR の Artifacts タブで成果物を共有（プレビュー）](https://blog.github.com/changelog/2026-12-15-pull-request-artifacts-public-preview/) `プレビュー` `Collaboration Tools`
  <br>Pull request に Markdown や HTML の成果物（分析、デモ、比較など）を添付できる Artifacts タブが公開プレビューになった。Feature Preview で有効にする。
- **12/16** [クラウドの Agent Merge がレビュー指摘とアラートも自動修正](https://blog.github.com/changelog/2026-12-15-agent-merge-in-the-cloud-adds-review-fixes-and-easier-rollout-at-scale/) `改善` `Copilot`
  <br>Agent Merge が Copilot と人のレビュー指摘、コードスキャンのアラートにも自動で対応するようになった。組織ポリシーで全 PR に自動有効化もできる。<br>利用条件: 全ての有料 Copilot プラン。費用は PR を開いたユーザーに課金される。
- **12/16** [Copilot Automations をリポジトリ間でコピー・共有可能に](https://blog.github.com/changelog/2026-12-15-copilot-automations-easier-sharing-and-new-tools/) `改善` `Copilot`
  <br>Automations をリポジトリ間でコピーしたり、リンクで共有したりできるようになった。Issue や PR の artifact の読み書き、ブランチ切り替えにも対応した。<br>利用条件: private と internal リポジトリで、全ての有料 Copilot プラン。
- **12/16** [GitHub Noodles が招待制のテクニカルプレビューに](https://blog.github.com/changelog/2026-12-15-github-noodles-in-technical-preview/) `プレビュー` `Collaboration Tools`
  <br>人とコーディングエージェントが共同で使う作業スペース Noodles が、招待制のテクニカルプレビューになった。決定事項、プロトタイプ、チェックリストを置ける。<br>利用条件: Copilot 機能は AI クレジットを消費し、別の Copilot プランが必要な場合がある。
- **12/16** [クラウドの Copilot でファイル操作・ターミナル・ポート転送が GA](https://blog.github.com/changelog/2026-12-15-new-ways-to-build-and-test-with-copilot-in-the-cloud/) `GA` `Copilot`
  <br>Copilot のクラウド環境で、ファイルの閲覧や受け渡し、ターミナル、ポート転送が GA になった。Tailscale 経由で社内リソースにも接続できる。<br>利用条件: ポート転送は 12 月から段階的に全プランへ展開中。
- **12/15** [Dependabot のバージョン更新を REST API で起動可能に](https://blog.github.com/changelog/2026-12-15-trigger-version-updates-from-the-dependabot-api-ga/) `GA` `Supply Chain Security`
  <br>Dependabot のバージョン更新を REST API で、個別のエントリーや複数エコシステムのグループ単位で起動できるようになった。ジョブの状態も確認できる。<br>利用条件: 全プランの github.com で GA。GHES は 3.25 で対応予定
- **12/15** [npm で bypass-2FA の GAT による直接公開を終了へ](https://blog.github.com/changelog/2026-12-14-npm-ending-bypass-2fa-direct-publishing-feb-28-2027-whats-next-ga/) `廃止` `Supply Chain Security` ／ 期日 **2027-02-28**
  <br>2027年2月28日に、2FA をバイパスする GAT による直接公開を終了し、該当トークンは自動で失効する。CI からの公開は trusted publishing への切り替えが必要になる。
- **12/15** [package firewall が Python パッケージに対応（プレビュー）](https://blog.github.com/changelog/2026-12-14-package-firewall-now-supports-pypi-packages/) `プレビュー` `Supply Chain Security`
  <br>PyPI から取得する Python パッケージも、Enterprise のポリシーで検査・遮断できるようになった。既知のマルウェアや脆弱性、最低経過日数などを設定できる。<br>利用条件: GitHub Enterprise Cloud（データ所在地つきを含む）でパブリックプレビュー。プレビュー期間中は無料

### ⚪ 低

- **12/19** [Copilot の Kimi K3 などのモデルを廃止](https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/) `モデル` `Copilot` ／ 期日 **2026-12-18**
- **12/19** [Gemini Helium が GitHub Copilot で GA](https://blog.github.com/changelog/2026-12-18-gemini-helium-in-github-copilot/) `モデル` `Copilot`
  <br>利用条件: 従量課金で提供元の標準価格が適用される。Copilot Pro 以上と Business / Enterprise で利用可能。年額のプレミアムリクエスト契約では使えない。
- **12/18** [VS Code のエージェント編集の二重計上を修正](https://blog.github.com/changelog/2026-12-17-corrected-vs-code-agent-counts-in-copilot-usage-metrics/) `改善` `Copilot` ／ 期日 **2026-12-11**
  <br>利用メトリクスで VS Code のエージェント編集が二重に数えられていた不具合を直した。2026年12月11日以降のレポートから1回ずつ数えられ、請求には影響しない。
- **12/18** [GitHub Code Quality は有効化前に請求設定が必要に](https://blog.github.com/changelog/2026-12-17-billing-prerequisites-for-enabling-code-quality-ga/) `変更` `Application Security`
  <br>Team と GHEC で、非公開・内部リポジトリに Code Quality を有効化するには組織の請求設定が必要になった。既存の設定は変わらない。
- **12/17** [Xcode 27.3 で GitHub Copilot が GA（Xcode 内蔵）](https://blog.github.com/changelog/2026-12-16-github-copilot-in-xcode-now-in-stable-ga/) `GA` `Copilot`
  <br>Xcode 27.3 から、Xcode 標準のコーディングアシスタントで GitHub Copilot を使えるようになった。全ての Copilot プランに対応する。<br>利用条件: 全ての Copilot プランに対応。
- **12/16** [GHES のライセンスを REST API でダウンロード可能に](https://blog.github.com/changelog/2026-12-16-ghes-metered-license-apis-ga/) `GA` `Enterprise`
  <br>Enterprise の所有者などが、最新の従量課金型 GHES ライセンスを REST API で取得できるようになった。既存のライセンスを取得するだけで、作成や更新はしない。
- **12/16** [Secret scanning に Datadog と Siemens の検出パターンを追加](https://blog.github.com/changelog/2026-12-15-new-secret-scanning-alerts-for-datadog-and-siemens-ga/) `改善` `Application Security`
  <br>Secret scanning が Datadog v2 アプリケーションキーと Siemens のコードトークンを検出するようになった。公開リポジトリは無料で、組織の非公開リポジトリは Secret Protection が必要。<br>利用条件: 組織の非公開・内部リポジトリは GitHub Secret Protection が必要。
- **12/16** [Copilot の一部モデルが 2026-12-14 に廃止](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/) `モデル` `Copilot` ／ 期日 **2026-12-14**
- **12/16** [Kimi K3.1 Pro が GitHub Copilot で利用可能に](https://blog.github.com/changelog/2026-12-15-kimi-k3-1-pro-is-now-available-in-github-copilot/) `モデル` `Copilot`
  <br>利用条件: 従量課金（AI クレジット）。Business と Enterprise は既定で無効で、ポリシーで有効にする。
- **12/16** [GHEC のデータ常駐がインドとブラジルで GA](https://blog.github.com/changelog/2026-12-15-github-enterprise-cloud-with-data-residency-in-brazil-is-generally-available/) `GA` `Enterprise Management Tools`
  <br>GitHub Enterprise Cloud のデータ常駐（保管地域の指定）が、インドとブラジルで GA になった。Codespaces や Copilot の現地処理はまだ提供されていない。
- **12/16** [GHES 3.23 が GA、Projects の絞り込みや AI 秘密検出など](https://blog.github.com/changelog/2026-12-15-github-enterprise-server-3-23-ga/) `GA` `Enterprise Management Tools`
  <br>GitHub Enterprise Server 3.23 が GA になった。Projects のフィルタ強化、ネットワーク内で完結する AI 秘密検出（プレビュー）、Actions のキャッシュ制限などが入った。

## 12/7 〜 12/13（17 件：高 4・中 10・低 3）

### 🔴 高

- **12/12** [Copilot 利用状況レポートの数え方変更と 1 月からの採用フェーズ定義変更](https://blog.github.com/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/) `変更` `Copilot`
  <br>12月10日以降、コードレビューはクラウドエージェントに数えず、1 回のレビューを 1 セッションとして数える。1 月からは採用フェーズの定義が変わり、版は v2 として区別される。<br>利用条件: Enterprise・Organization の管理者など、メトリクス閲覧権限を持つ人が対象。Copilot usage metrics ポリシーが必要
- **12/11** [Issue artifacts が GA](https://blog.github.com/changelog/2026-12-10-issue-artifacts-ga/) `GA` `Projects and Issues`
  <br>Issue に計画・調査メモ・HTML などの成果物を添付できる機能が GA になった。Copilot app のセッションで作った成果物は自動で Issue に付くようになった。<br>利用条件: GitHub Free・Team・Enterprise Cloud（github.com）で利用可能。GHES は 3.25 での対応が予定されている
- **12/9** [Dependabot のセルフホストランナーは Docker 23 以上が必要に](https://blog.github.com/changelog/2026-12-08-dependabot-will-require-docker-v23-or-higher-ga/) `変更` `Supply Chain Security` ／ 期日 **2027-02-01**
  <br>2027年2月1日から、Docker を使う Dependabot のセルフホストランナーは Docker Engine 23.0.0 以上が必要になる。古いバージョンでは Dependabot のジョブが失敗する。
- **12/9** [Actions のワークフローログのシークレット検出が GA](https://blog.github.com/changelog/2026-12-08-secret-scanning-alerts-for-github-actions-workflow-logs/) `GA` `Application Security`
  <br>Actions のワークフローログに残った対応済みのシークレットを検出してアラートを出せるようになった。過去のログは対象外で、検出時は認証情報の再発行が必要になる。<br>利用条件: GitHub Enterprise Cloud で GitHub Secret Protection か GitHub Advanced Security が必要。Enterprise のポリシーで既定はオフ

### 🟡 中

- **12/13** [Copilot の決定モデルを SDK と非対話 CLI で利用可能に](https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/) `プレビュー` `Copilot`
  <br>はい・いいえ、選択式、スコアの判定を 1 回の呼び出しで行う決定モデルを、Copilot SDK と非対話の Copilot CLI から使えるようになった。<br>利用条件: 全 Copilot プランでパブリックプレビュー。対話型クライアントやモデル選択画面では使えない
- **12/11** [Issue の状態とリポジトリボードのプレビュー改善](https://blog.github.com/changelog/2026-12-10-issue-statuses-and-repository-boards-public-preview-improvements-public-preview/) `改善` `Projects and Issues`
  <br>プロジェクトの Status と Issue の状態を同期するかを選べるようになった（既定はオフ）。ボードの Status 列を隠したり、ピン留めしたビューを一覧で管理したりできる。
- **12/11** [Copilot のプログラムによるツール呼び出しがプレビュー](https://blog.github.com/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/) `プレビュー` `Copilot`
  <br>モデルがツール呼び出しを短い JavaScript にまとめて実行できるようになり、往復回数と費用を減らせる。既定はオフで、各クライアントで個別に有効にする。<br>利用条件: 全 Copilot プランでパブリックプレビュー。Business と Enterprise は組織の既存ポリシーに従う
- **12/11** [GitHub Desktop 4.0 でアカウントごとのコミット設定と Copilot によるコミット分割](https://blog.github.com/changelog/2026-12-10-github-desktop-4-0-account-aware-authorship-and-copilot-assisted-commits-ga-ga/) `GA` `Client Apps`
  <br>アカウントごとにコミット用の名前とメールを設定できるようになった。Copilot が変更内容を目的別の複数コミットに分けて作る機能も加わった。<br>利用条件: Copilot 関連の機能は Copilot の契約が必要。全 Copilot プランで利用可能
- **12/11** [Copilot の画像生成が GA](https://blog.github.com/changelog/2026-12-10-image-generation-in-copilot-ga/) `GA` `Copilot`
  <br>チャットで説明すると、プロジェクトに保存できる画像を生成・編集できるようになった。生成画像に任意で「AI 生成」の透かしを入れられる。<br>利用条件: Pro・Pro+・Business・Enterprise で利用可能。画像生成は別途課金され、AI クレジットを消費する
- **12/10** [GitHub Copilot app で Word・Excel・PowerPoint を扱えるように](https://blog.github.com/changelog/2026-12-09-create-and-edit-word-excel-and-powerpoint-files-in-the-github-copilot-app/) `プレビュー` `Copilot`
  <br>Copilot app の中で Office ファイルを作成・編集でき、OneDrive や SharePoint のファイルを開いて複数人で同時に編集できる。<br>利用条件: パブリックプレビュー。Business と Enterprise は既定で無効で、Copilot のポリシーで有効化する。Microsoft アカウントでのサインインが必要
- **12/10** [Copilot コードレビューのコメント重要度フィルター](https://blog.github.com/changelog/2026-12-09-filter-comments-by-severity-in-copilot-code-review-ga/) `GA` `Copilot`
  <br>リポジトリ設定で、Copilot コードレビューが投稿するコメントの重要度（すべて・中以上・高のみ）を選べるようになった。既定はすべてのままで変更は不要。<br>利用条件: Copilot コードレビューが使えるプラン（Pro・Pro+・Max・Business・Enterprise）で利用可能
- **12/9** [動きのないリポジトリで Dependabot アラートが自動停止](https://blog.github.com/changelog/2026-12-08-dependabot-alerts-on-inactive-repos-on-github-com-move-to-cold-storage-ga/) `変更` `Supply Chain Security`
  <br>1 年間動きのないリポジトリでは Dependabot アラートが自動で止まり、既存のアラートはアーカイブされる。プッシュすると再開し、アーカイブは復元できる。<br>利用条件: 全プランの github.com と、データ所在地つきの GitHub Enterprise Cloud が対象
- **12/9** [カスタムパターンの試行実行を REST API で操作可能に](https://blog.github.com/changelog/2026-12-08-manage-custom-pattern-dry-runs-via-rest-api/) `GA` `Application Security`
  <br>シークレットスキャンのカスタムパターンの試行実行を REST API で開始・確認・キャンセルできるようになった。1 回で最大 100 パターンまで試せる。<br>利用条件: 組織の Team・Enterprise で GitHub Secret Protection が必要。Enterprise 向けは classic PAT の admin:enterprise が必要
- **12/8** [Visual Studio の Copilot 11 月アップデート](https://blog.github.com/changelog/2026-12-07-github-copilot-in-visual-studio-november-update-2/) `GA` `Copilot`
  <br>Visual Studio 2026 の Copilot Chat が新しい体験を既定にし、指示ファイル・スキル・MCP サーバーを画面から管理できるようになった。Change Groups で大きな PR の確認も支援される。<br>利用条件: 全 Copilot プラン（Free を含む）で利用可能

### ⚪ 低

- **12/12** [GPT-6.3 Astra が Copilot で GA](https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/) `モデル` `Copilot`
  <br>利用条件: Pro+・Max・Business・Enterprise で利用可能。従量課金でモデルピッカーから選ぶ
- **12/11** [npm パッケージへの組織アクセスを確認・削除可能に](https://blog.github.com/changelog/2026-12-10-view-and-remove-organization-access-to-your-npm-packages/) `改善` `Supply Chain Security`
  <br>npm のパッケージ設定に Organizations の欄が加わり、直接付与された組織のアクセスを確認・削除できるようになった。
- **12/9** [Lightfield のシークレット検出を追加、Google の誤検知を減らす](https://blog.github.com/changelog/2026-12-08-secret-scanning-adds-lightfield-cuts-google-false-positives-ga/) `改善` `Application Security`
  <br>シークレットスキャンに Lightfield の API キーの検出が加わった。Google の検出では誤検知を減らす除外処理も入った。<br>利用条件: 公開リポジトリは無料。組織の private・internal リポジトリは GitHub Secret Protection が必要

## 12/1 〜 12/6（24 件：高 5・中 16・低 3）

### 🔴 高

- **12/5** [新規の GitHub App / OAuth App は期限付きユーザートークンのみに](https://blog.github.com/changelog/2026-12-04-require-expiring-user-tokens-for-new-github-apps-and-oauth-apps-ga-ga/) `変更` `Application Security` ／ 期日 **2027-01-05**
  <br>2027年1月5日以降に登録する新規の GitHub App と OAuth App は、期限付きのユーザーアクセストークンしか使えなくなる。有効期限は8時間で、リフレッシュトークンによる更新に対応しておく必要がある。
- **12/3** [課金利用レポート API は 24 か月分だけになる](https://blog.github.com/changelog/2026-12-02-billing-usage-report-api-limited-to-the-past-24-months/) `変更` `Announcement` ／ 期日 **2027-01-01**
  <br>2027 年 1 月 1 日から、課金利用レポートの REST API は過去 24 か月分だけを返すようになる。古いデータが必要なら、それまでに書き出す。
- **12/3** [利用状況レポートに user_id 列が追加、後ろの列がずれる](https://blog.github.com/changelog/2026-12-02-usage-reports-now-include-a-user-id-column/) `変更` `Account Management`
  <br>利用状況レポートに user_id 列が追加され、その後ろの列が 1 つずつ右にずれた。列の位置で読むスクリプトは、列名で読むように直す必要がある。
- **12/1** [OAuth と GitHub App のコールバック URL に # を使うと拒否](https://blog.github.com/changelog/2026-11-30-deprecating-redirect-uri-fragments-for-oauth-and-github-apps/) `廃止` `Application Security` ／ 期日 **2027-02-01**
  <br>2027 年 2 月 1 日から、URL の # 以降（フラグメント）を含むリダイレクト URI の認可リクエストが拒否される。設定に残っていれば先に削除する。<br>利用条件: github.com の Free、Team、Enterprise Cloud。GHES は対象外
- **12/1** [Code Quality の設定反映の不具合を修正、課金増のおそれ](https://blog.github.com/changelog/2026-11-30-github-code-quality-enablement-and-disablement-fixes/) `改善` `Application Security`
  <br>組織の Code Quality 設定が一部のリポジトリに反映されない不具合を修正した。修正で有効になったリポジトリは、料金が増えるおそれがある。<br>利用条件: Team と Enterprise Cloud。Code Quality の利用料と GitHub Actions の利用料が増えるおそれがある

### 🟡 中

- **12/5** [請求先メールアドレスの確認機能が利用可能に](https://blog.github.com/changelog/2026-12-04-billing-contact-emails-need-verification/) `改善` `Account Management`
  <br>組織と Enterprise の請求先メールに確認の仕組みが加わり、管理者は各連絡先の確認状況を見られるようになった。未確認の連絡先にも請求メールは届き続ける。<br>利用条件: GitHub.com と GitHub Enterprise Cloud で利用可能
- **12/5** [Copilot 利用メトリクス API にユーザー別の PR 活動を追加](https://blog.github.com/changelog/2026-12-04-copilot-usage-metrics-api-adds-pull-request-activity-to-user-reports/) `改善` `Copilot`
  <br>利用メトリクス API の 1 日・28 日レポートに、ユーザーごとの PR 作成・レビュー・マージ数が追加された。既存の項目は変わらない。<br>利用条件: 管理者権限（Enterprise Owner、組織 Owner など）が必要。Copilot 利用メトリクスのポリシーを有効にする必要がある
- **12/5** [VS Code 1.145〜1.148 の更新、ブラウザ操作などを追加](https://blog.github.com/changelog/2026-12-04-github-copilot-in-visual-studio-code-november-2026-releases/) `その他` `Copilot`
  <br>11 月の VS Code 1.145〜1.148 で、Browser Use（プレビュー）、Inbox 表示、チャットの別ウィンドウなどが追加された。サンドボックスの権限も改善された。<br>利用条件: Browser Use は GitHub Copilot のブラウザ拡張機能と Node.js 22 以降が必要
- **12/5** [Code Quality にカバレッジ表示がプレビューで追加](https://blog.github.com/changelog/2026-12-04-repository-code-coverage-view-is-now-in-public-preview/) `プレビュー` `Application Security`
  <br>リポジトリごとのコードカバレッジを見られる表示が、Code Quality にプレビューで追加された。過去 30 日の推移と目標値を確認できる。<br>利用条件: GitHub Team と Enterprise Cloud。GHES は対象外。Code Quality の有効化と Cobertura XML のアップロードが必要
- **12/4** [Copilot の server-to-server 認証が正式提供に](https://blog.github.com/changelog/2026-12-03-github-copilot-server-to-server-authentication-is-now-generally-available/) `GA` `Copilot`
  <br>GitHub App のインストールトークンを使い、ユーザーの認証情報なしで組織の Copilot を呼び出せる方式が正式提供になった。利用は App をインストールした組織に課金される。<br>利用条件: Copilot の利用は組織に課金。Copilot SDK で作るサービス向け
- **12/4** [PR の Overview ページが更新、新版をプレビューで試せる](https://blog.github.com/changelog/2026-12-03-pull-request-overview-page-improvements-nov-16-30-public-preview/) `プレビュー` `Collaboration Tools`
  <br>PR の Overview ページが更新され、ブランチ更新やマージキューの操作がしやすくなった。新しいページは、プレビューで任意に切り替えられる。
- **12/4** [Copilot のコードレビューで依存関係の脆弱性とライセンスを検査](https://blog.github.com/changelog/2026-12-03-copilot-code-review-dependency-scans/) `プレビュー` `Copilot`
  <br>PR で追加された依存パッケージの脆弱性とライセンスを、Copilot のコードレビューが検査して指摘するプレビューが始まった。初期設定はオフ。<br>利用条件: Copilot Pro、Pro+、Max、Business、Enterprise。レビューの AI クレジットに加算される
- **12/4** [Issue の新しいタイムラインがプレビューで開始](https://blog.github.com/changelog/2026-12-03-focused-issue-timeline-in-public-preview/) `プレビュー` `Projects and Issues`
  <br>Issue の会話を見やすくした新しいタイムラインがオプトインで試せるようになった。関連 Issue や PR が一覧にまとまり、いつでも元に戻せる。<br>利用条件: github.com の全プラン。GHES は対象外
- **12/4** [Copilot に 17 サービスのコネクターが追加](https://blog.github.com/changelog/2026-12-03-connect-azure-devops-trello-cypress-and-more-to-copilot/) `プレビュー` `Copilot`
  <br>Azure DevOps、Trello、Cypress など 17 サービスを Copilot のコネクターとして接続できるようになった。既存の 30 以上と同じ手順で使う。<br>利用条件: 全プランでプレビュー。Business と Enterprise は管理者が Editor preview features ポリシーを有効にする必要がある
- **12/4** [SHA-256 の Git リポジトリがプレビューで利用可能に](https://blog.github.com/changelog/2026-12-03-sha-256-git-repositories-are-now-in-public-preview/) `プレビュー` `Collaboration Tools`
  <br>SHA-256 を選んで新しいリポジトリを作れるプレビューが始まった。既存のリポジトリは SHA-1 のままで、作成後の変更はできない。
- **12/3** [AI 利用 API でモデルごとのトークン数が取れるように](https://blog.github.com/changelog/2026-12-02-per-model-token-breakdown-in-the-ai-usage-rest-api/) `改善` `Copilot`
  <br>AI クレジットの利用 API で、モデルごとの入力・出力などのトークン数が取れるようになった。12 月 1 日以降の利用分から記録される。<br>利用条件: Copilot Business と Enterprise の管理者、Copilot for individuals の利用者が取得できる
- **12/2** [公開リポジトリの pull_request_target が既定でブロックに](https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/) `変更` `Actions` ／ 期日 **2026-12-02**
  <br>2026 年 12 月 2 日から、公開リポジトリでフォークからの pull_request_target ワークフローが既定で実行されなくなった。必要なら event policy で許可する。<br>利用条件: github.com の Free、Team、Enterprise Cloud の公開リポジトリ
- **12/2** [Copilot の組織別モデルルールが 2027 年 1 月に削除](https://blog.github.com/changelog/2026-12-01-deprecation-of-org-model-targeting-rules-preview/) `廃止` `Enterprise Management Tools` ／ 期日 **2027-01-12**
  <br>Copilot の組織別モデルルールのプレビューが終了し、2027 年 1 月 12 日に削除される。ルールを使っていれば、期限前に組織のモデル設定へ移す。
- **12/2** [2027 年 1 月から組織・企業の利用上限が導入される](https://blog.github.com/changelog/2026-12-01-upcoming-github-platform-updates-to-protect-the-customer-experience/) `変更` `Platform Governance` ／ 期日 **2027-01-05**
  <br>2027 年 1 月 5 日から、組織あたりのユーザー数などに上限が設けられる。上限に達すると、メンバー追加などの増加する操作が止まる。<br>利用条件: github.com の Free、Team、Enterprise Cloud と ghe.com。GHES は対象外
- **12/2** [GitHub のコマンドパレットを作り直し、正式提供に](https://blog.github.com/changelog/2026-12-01-a-rebuilt-command-palette-is-now-generally-available/) `GA` `Ecosystem and Accessibility`
  <br>コマンドパレットが作り直され正式提供になった。リポジトリや Issue の検索、テーマ変更などをキーボードで行える。Ctrl+K で開く。
- **12/1** [npm で複数パッケージを 1 回の承認でまとめて公開可能に](https://blog.github.com/changelog/2026-11-30-npm-batch-approval-releases-for-staged-packages/) `改善` `Supply Chain Security`
  <br>npm の Publishing Plans で、複数パッケージのバージョンを 1 つの束にして 2FA 承認を 1 回で済ませられるようになった。承認は内容に紐づく。

### ⚪ 低

- **12/4** [CodeQL 2.27.5 と 2.27.6 が公開、検出が増加](https://blog.github.com/changelog/2026-12-04-codeql-2-27-5-6-improves-precision-and-updates-bundled-jdk/) `改善` `Application Security`
  <br>CodeQL 2.27.5 で Rust の安全でない逆シリアル化などの検出が増えた。2.27.6 は同梱の JDK を更新し、Java4Shell への対策を含む。
- **12/1** [Claude Opus 4.8 (fast) を Copilot で廃止](https://blog.github.com/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026/) `モデル` `Copilot` ／ 期日 **2026-11-30**
- **12/1** [JetBrains 版 Copilot に自動化と新しいモデル設定が追加](https://blog.github.com/changelog/2026-11-30-automation-and-more-in-github-copilot-for-jetbrains/) `その他` `Copilot`
  <br>JetBrains 版 Copilot で定期実行の自動化（プレビュー）や Microsoft Foundry のモデル設定などが追加された。IDE 2025.2 のサポートは終了した。
