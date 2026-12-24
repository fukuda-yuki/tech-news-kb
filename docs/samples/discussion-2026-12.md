> **これは見本です**（2026-12-24 作成）。形と優先度の付け方を確かめるためのもので、毎日の自動更新はまだ動いていません。

- 対象: 2026-12-01 〜 12-24 に公開された GitHub Changelog 85 件
- 内訳: 要対応 16 ／ 高 12 ／ 中 34 ／ 低 23
- 日付は記事の公開日（日本時間）。各区分の中は新しい順

## ⚠️ 要対応（16 件）

廃止、既定の動作の変更、課金の変更など、こちら側で確認や対応が要りそうなもの。

- **12/17** [GitHub CLI の新規サインインは期限付きトークンが既定に](https://blog.github.com/changelog/2026-12-16-github-cli-expiring-tokens-by-default-for-new-logins-ga/) `変更` `Application Security`
  <br>CLI 2.108 以降、OAuth デバイスフローで新規サインインすると期限付きトークンが既定になる。既存の認証は自動では変わらず、スクリプトが保存したトークンは再取得が必要。
- **12/17** [GitHub Enterprise Importer の新 IP 範囲を許可リストに追加](https://blog.github.com/changelog/2026-12-16-adding-new-github-enterprise-importer-gei-ip-ranges-to-support-gc-cus-02-traffic/) `変更` `Enterprise Management Tools` ／ 期日 **2027-01-15**
  <br>移行の許可リストを使っている場合、新たに 6 件の IP 範囲を追加する必要がある。2027年1月15日から必須になる。
- **12/16** [VS Code Chat の /security-review で秘密情報スキャン](https://blog.github.com/changelog/2026-12-15-on-demand-secret-scanning-expands-to-vs-code-chat/) `プレビュー` `Copilot` ／ 期日 **2027-01-29**
  <br>VS Code Chat の /security-review でも秘密情報スキャンが使えるようになった。2027年1月29日からは既定で実行される（現在はオプトイン）。
- **12/16** [Copilot code review の各機能が GA、既定は 2027年1月に変更](https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/) `GA` `Copilot` ／ 期日 **2027-01-14**
  <br>Adaptive・Max・秘密情報スキャン等が GA。2027年1月14日に既定のレビュー強度が Balanced から Adaptive に変わり、Balanced の継続は設定が必要。
- **12/15** [npm の2FA回避トークンによる直接公開を2027年2月に終了](https://blog.github.com/changelog/2026-12-14-npm-ending-bypass-2fa-direct-publishing-feb-28-2027-whats-next-ga/) `廃止` `Supply Chain Security` ／ 期日 **2027-02-28**
  <br>2027年2月28日以降、2FA を回避する npm の granular access token による直接公開は終了し、そのトークンは自動失効します。CI からの公開は trusted publishing への移行が推奨されます。
- **12/12** [Copilot 利用レポートの集計方法が変更](https://blog.github.com/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/) `変更` `Copilot` ／ 期日 **2026-12-10**
  <br>コードレビューが cloud agent の利用に含まれなくなり、レビュー1件が1セッションとして数えられるようになりました（2026年12月10日以降の集計）。課金には影響ありません。
- **12/9** [Dependabot の self-hosted runner は Docker 23 以上が必要に](https://blog.github.com/changelog/2026-12-08-dependabot-will-require-docker-v23-or-higher-ga/) `変更` `Supply Chain Security` ／ 期日 **2027-02-01**
  <br>2027年2月1日以降、Docker を使う Dependabot の self-hosted runner は Docker Engine 23.0.0 以上が必要になります。古いバージョンのジョブは失敗するため、ランナーの Docker を確認してください。
- **12/9** [非アクティブなリポジトリの Dependabot alerts を自動停止](https://blog.github.com/changelog/2026-12-08-dependabot-alerts-on-inactive-repos-on-github-com-move-to-cold-storage-ga/) `変更` `Supply Chain Security`
  <br>1年以上アクティビティのないリポジトリでは Dependabot alerts が自動で無効になり、既存のアラートはアーカイブされます。プッシュすると自動で再有効化され、設定からも戻せます。<br>利用条件: github.com の全プラン・GHEC（データレジデンシー含む）
- **12/5** [新規の GitHub App・OAuth App はユーザートークンの期限付きのみ](https://blog.github.com/changelog/2026-12-04-require-expiring-user-tokens-for-new-github-apps-and-oauth-apps-ga-ga/) `変更` `Application Security` ／ 期日 **2027-01-05**
  <br>2027年1月5日以降に登録する新規の GitHub App と OAuth App は、期限付きのユーザートークンのみになります（有効期限8時間）。既存のトークンは影響を受けません。
- **12/3** [billing usage report API は過去 24 か月分のみに](https://blog.github.com/changelog/2026-12-02-billing-usage-report-api-limited-to-the-past-24-months/) `変更` `Announcement` ／ 期日 **2027-01-01**
  <br>2027年1月1日から billing usage report の REST API は過去 24 か月分のみ返すようになる。それより古いデータが必要なら、それまでにエクスポートしておく必要がある。<br>利用条件: 全プラン（Enterprise は GitHub Enterprise Cloud）
- **12/3** [利用レポートに user_id 列を追加、列位置がずれる](https://blog.github.com/changelog/2026-12-02-usage-reports-now-include-a-user-id-column/) `変更` `Account Management`
  <br>利用レポートに user_id 列が追加され、username 以降の列が右に 1 つずれる。列の位置で読んでいるスクリプトは、ヘッダー名で読むよう修正が必要。<br>利用条件: GitHub Enterprise Cloud / Team
- **12/2** [公開リポジトリで pull_request_target を既定でブロック](https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/) `変更` `Actions` ／ 期日 **2026-12-02**
  <br>2026年12月2日から、公開リポジトリの pull_request_target ワークフローは既定でブロックされる。フォークの PR を扱うワークフローは pull_request への変更かポリシーでの許可が必要。<br>利用条件: GitHub Free / Team / Enterprise Cloud（公開リポジトリ）
- **12/2** [Copilot の組織別モデルルールが 2027年1月に廃止](https://blog.github.com/changelog/2026-12-01-deprecation-of-org-model-targeting-rules-preview/) `廃止` `Enterprise Management Tools` ／ 期日 **2027-01-12**
  <br>Copilot の組織別モデルルール（targeted model rules）は 2027年1月12日に廃止され、残ったルールは移行後に削除される。自分で移行するなら、各組織のモデル設定を変えてからルールを削除する。<br>利用条件: Copilot Business / Copilot Enterprise
- **12/2** [2027年1月から組織・エンタープライズに利用上限を導入](https://blog.github.com/changelog/2026-12-01-upcoming-github-platform-updates-to-protect-the-customer-experience/) `変更` `Platform Governance` ／ 期日 **2027-01-05**
  <br>2027年1月5日から組織・エンタープライズにユーザー数やチーム数などの上限が導入される。上限に達すると、メンバー追加や組織作成がブロックされることがある。<br>利用条件: Free / Team / Enterprise Cloud（GHES は対象外）
- **12/1** [OAuth・GitHub App の URI フラグメントを 2027年2月から拒否](https://blog.github.com/changelog/2026-11-30-deprecating-redirect-uri-fragments-for-oauth-and-github-apps/) `変更` `Application Security` ／ 期日 **2027-02-01**
  <br>2027年2月1日以降、URL フラグメント（#）を含むリダイレクト URI の OAuth 認可リクエストは拒否される。GitHub App・OAuth App のコールバック URL から # 以降を削除しておく必要がある。<br>利用条件: Free / Team / Enterprise Cloud（GHES は対象外）
- **12/1** [Code Quality の設定反映の不具合を修正、課金に注意](https://blog.github.com/changelog/2026-11-30-github-code-quality-enablement-and-disablement-fixes/) `変更` `Application Security`
  <br>Code Quality の設定が一部リポジトリで反映されなかった不具合を修正。補正で有効化された分は課金が増える可能性があり、設定と請求を確認したい。<br>利用条件: GitHub Team / Enterprise Cloud

## 優先度 高（12 件）

使っている領域の正式提供（GA）や大きな新機能。

- **12/19** [GitHub Apps が Actions のワークフローを認証情報として信頼](https://blog.github.com/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/) `プレビュー` `Actions`
  <br>Actions の OIDC トークンで GitHub App の認証ができるようになった（パブリックプレビュー）。秘密鍵を Actions secret に置く必要が減る。対象は所有 org 内の private App のみ。
- **12/18** [GitHub Mobile での Copilot を個別に制御するポリシー](https://blog.github.com/changelog/2026-12-18-standalone-policy-for-copilot-in-github-mobile-ga/) `GA` `Copilot`
  <br>GitHub Mobile の Copilot を GitHub.com とは別にエンタープライズ設定で制御できるようになった（GA）。既定では親ポリシーの値を継承する。<br>利用条件: Copilot Business / Copilot Enterprise
- **12/18** [シークレットリスク評価に、エンタープライズの公開漏えい件数を表示](https://blog.github.com/changelog/2026-12-17-secret-risk-assessments-show-enterprise-public-leaks/) `改善` `Application Security`
  <br>GitHub Secret Protection が未契約でも、シークレットリスク評価で親エンタープライズの公開漏えい件数を確認できるようになった（GA）。組織の管理者が閲覧するにはエンタープライズ権限が必要。<br>利用条件: GitHub Enterprise Cloud（Secret Protection の契約は不要）
- **12/16** [Enterprise Cloud のインド・ブラジル データレジデンシーが GA](https://blog.github.com/changelog/2026-12-15-github-enterprise-cloud-with-data-residency-in-brazil-is-generally-available/) `GA` `Enterprise Management Tools`
  <br>GitHub Enterprise Cloud のデータ保管地域にインドとブラジルが加わり一般提供になった。Codespaces（ブラジル）と Copilot の現地処理は未提供。<br>利用条件: GitHub Enterprise Cloud
- **12/16** [Copilot がクラウドセッションでコンピューターユースに対応](https://blog.github.com/changelog/2026-12-15-github-copilot-computer-use-available-on-linux-and-in-the-cloud-select-an-option/) `その他` `Copilot`
  <br>クラウドセッションの Copilot が、デスクトップアプリやクラウド内のブラウザを操作して、実行・テスト・デバッグできるようになった。操作の画面やビデオも共有できる。
- **12/16** [Copilot クラウドのファイル・ターミナル・ポート転送が GA](https://blog.github.com/changelog/2026-12-15-new-ways-to-build-and-test-with-copilot-in-the-cloud/) `GA` `Copilot`
  <br>クラウド上の Copilot 環境で、ファイルの閲覧・アップロード・ダウンロード、ターミナル操作、ポート転送、Tailscale 接続ができるようになり GA した。
- **12/11** [Issue artifacts が GA](https://blog.github.com/changelog/2026-12-10-issue-artifacts-ga/) `GA` `Projects and Issues`
  <br>Issue に計画・調査メモ・HTML などの成果物（artifact）を添付できる機能が GA になりました。GitHub Copilot app からの作成や gh CLI からの操作もできます。<br>利用条件: GitHub Free / Team / GHEC（github.com）
- **12/11** [GitHub Copilot の画像生成が GA](https://blog.github.com/changelog/2026-12-10-image-generation-in-copilot-ga/) `GA` `Copilot`
  <br>GitHub Copilot のチャットで画像を生成・編集し、プロジェクトに保存できるようになりました。画像生成は別課金で、AI クレジットを消費します。<br>利用条件: Copilot Pro / Pro+ / Business / Enterprise
- **12/9** [Actions のワークフローログのシークレット検出が GA](https://blog.github.com/changelog/2026-12-08-secret-scanning-alerts-for-github-actions-workflow-logs/) `GA` `Application Security`
  <br>ワークフローログ内の対応済みシークレットを secret scanning が検出し、アラートを出せるようになりました。検出時は資格情報のローテーションが必要です。<br>利用条件: GHEC で GitHub Secret Protection または GitHub Advanced Security の契約が必要
- **12/8** [Visual Studio 2026 の Copilot が11月版で更新](https://blog.github.com/changelog/2026-12-07-github-copilot-in-visual-studio-november-update-2/) `GA` `Copilot`
  <br>Visual Studio 2026 の Copilot が 11 月版で更新されました。チャットの新体験が既定になり、指示ファイル・スキル・MCP サーバーを画面で管理でき、Git の競合解消も Copilot で行えます。<br>利用条件: 全 GitHub Copilot プラン（Business 含む）
- **12/4** [Copilot SDK のサーバー間認証が GA に](https://blog.github.com/changelog/2026-12-03-github-copilot-server-to-server-authentication-is-now-generally-available/) `GA` `Copilot`
  <br>GitHub App のインストールトークンで、利用者の認証情報なしに組織の名義で Copilot を呼び出せるようになり、正式提供になった。利用料は App を入れた組織に計上される。
- **12/2** [GitHub のコマンドパレットが刷新され正式提供に](https://blog.github.com/changelog/2026-12-01-a-rebuilt-command-palette-is-now-generally-available/) `GA` `Ecosystem and Accessibility`
  <br>GitHub のコマンドパレット（Ctrl+K / Command+K）が作り直され、正式提供になった。キーボード操作と画面読み上げへの対応が強化された。

## 優先度 中（34 件）

プレビューや中くらいの改善。

- **12/22** [github.com のメール通知の不具合を修正](https://blog.github.com/changelog/2026-12-21-email-notification-fixes-on-github-com/) `改善` `Community Engagement` — メールのヘッダーや「Pull Request pushes」設定の不具合を修正。特定の .github リポジトリのメールフィルタは調整が必要。
- **12/22** [Issue タイムラインのプレビューを既定でオンに、Draft ステータス追加](https://blog.github.com/changelog/2026-12-21-issue-timeline-preview-on-by-default-and-draft-issue-status/) `プレビュー` `Projects and Issues` — github.com でイシューのタイムラインプレビューが既定でオンになり、Draft ステータスも追加された。オプトアウトは可能。（利用条件: 全プラン）
- **12/21** [code scanning の SARIF 処理完了を Webhook で通知](https://blog.github.com/changelog/2026-12-21-new-webhook-event-for-sarif-processing-completion/) `プレビュー` `Application Security` — SARIF アップロードの処理完了を code_scanning_analysis Webhook で受け取れるようになった（github.com でパブリックプレビュー）。
- **12/18** [AI Scan に弱い暗号・古典暗号の検出を追加](https://blog.github.com/changelog/2026-12-18-ai-scan-support-for-cryptographic-strength-and-pqc-migration-alerts-public-previ/) `プレビュー` `Application Security` — AI Scan が弱い暗号や PQC 移行で見直すべき古典暗号の利用箇所をアラートで示す（プレビュー）。（利用条件: 公開リポジトリは無料。非公開は Code Security または GitHub Advanced Security の契約が必要）
- **12/18** [VS Code のエージェント編集の利用指標二重計上を修正](https://blog.github.com/changelog/2026-12-17-corrected-vs-code-agent-counts-in-copilot-usage-metrics/) `変更` `Copilot` — VS Code のエージェント編集の二重計上を修正。2026-12-11 以降のレポートで数値が下がる（課金への影響はなし）。（利用条件: 利用指標ポリシーの有効化が必要）
- **12/18** [Copilot app のバージョンを利用指標 API で取得可能に](https://blog.github.com/changelog/2026-12-17-copilot-app-versions-now-available-in-the-usage-metrics-api-ga/) `改善` `Copilot` — 利用指標 API のユーザー別レポートに、最後に確認された Copilot app のバージョンが加わった。（利用条件: Enterprise / Organization の管理者（利用指標ポリシーの有効化が必要））
- **12/18** [GitHub MCP server に Code Quality の指摘一覧ツールを追加](https://blog.github.com/changelog/2026-12-17-list-github-code-quality-findings-with-the-github-mcp-server/) `改善` `Application Security` — GitHub MCP server に list_code_quality_findings が加わり、AI エージェントから Code Quality の指摘を一覧・整理できるようになった。（利用条件: GitHub Code Quality（Team / Enterprise Cloud））
- **12/18** [PR の Overview で失敗チェックの再実行とレビュー取り消し](https://blog.github.com/changelog/2026-12-17-pull-request-overview-page-improvements-public-preview/) `プレビュー` `Collaboration Tools` — PR の新しい Overview 画面（プレビュー）で、失敗した Actions チェックの再実行やレビューの取り消しができるようになった。（利用条件: Free / Team / Enterprise（プレビュー））
- **12/18** [Copilot cloud の個人設定を dotfiles で同期できるように](https://blog.github.com/changelog/2026-12-17-sync-your-copilot-customizations-to-the-cloud-with-dotfiles/) `GA` `Copilot` — 個人用のスキル・カスタムエージェント・指示を dotfiles リポジトリに置くと、Copilot クラウドセッションに反映される。（利用条件: github.com / GitHub Enterprise Cloud）
- **12/18** [Code Quality は課金設定がないと有効化できない](https://blog.github.com/changelog/2026-12-17-billing-prerequisites-for-enabling-code-quality-ga/) `変更` `Application Security` — Code Quality をプライベートや内部リポジトリで新たに有効化するには課金設定が必要になった（既存設定は変わらない）。（利用条件: GitHub Team / GitHub Enterprise Cloud）
- **12/17** [Enterprise チームのメンバー上限が 15,000 人に](https://blog.github.com/changelog/2026-12-16-enterprise-teams-now-support-up-to-15000-members/) `改善` `Enterprise Management Tools` — GitHub Enterprise Cloud の Enterprise チームの上限が 5,000 人から 15,000 人に増えた。（利用条件: GitHub Enterprise Cloud）
- **12/17** [Copilot アプリで MCP Apps が使えるように（プレビュー）](https://blog.github.com/changelog/2026-12-16-mcp-apps-in-ghcp-app-public-preview/) `プレビュー` `Copilot` — MCP サーバーが返す対話型の画面（グラフ・ダッシュボード・フォームなど）を Copilot アプリで操作できる。
- **12/16** [AI Scan for repositories に週次の定期実行を追加](https://blog.github.com/changelog/2026-12-16-code-scanning-automatic-triggers-for-full-repo-ai-scans-public-preview/) `プレビュー` `Application Security` — リポジトリの AI Scan を default ブランチで週1回自動実行できるようになった（パブリックプレビュー）。（利用条件: GitHub Team / GitHub Enterprise Cloud）
- **12/16** [PR に Artifacts タブ、パブリックプレビューで提供開始](https://blog.github.com/changelog/2026-12-15-pull-request-artifacts-public-preview/) `プレビュー` `Collaboration Tools` — PR に Markdown や HTML の成果物（画像・デモ・分析など）を添付できる Artifacts タブが、パブリックプレビューで使えるようになった。
- **12/16** [Agent Merge がレビュー指摘とアラートも自動修正](https://blog.github.com/changelog/2026-12-15-agent-merge-in-the-cloud-adds-review-fixes-and-easier-rollout-at-scale/) `改善` `Copilot` — Agent Merge がレビュー指摘とコードスキャンアラートも自動修正するようになり、組織ポリシーで一括有効化もできる。（利用条件: 全有料 Copilot プラン）
- **12/16** [Copilot Automations のコピー・共有と Artifacts 対応](https://blog.github.com/changelog/2026-12-15-copilot-automations-easier-sharing-and-new-tools/) `改善` `Copilot` — 自動化をリポジトリ間でコピーしたり、リンクで共有できるようになった。Artifacts の読み書きやブランチ切り替えも可能。（利用条件: 全有料 Copilot プラン（private / internal リポジトリ））
- **12/16** [GitHub Noodles が技術プレビューに（招待制）](https://blog.github.com/changelog/2026-12-15-github-noodles-in-technical-preview/) `プレビュー` `Collaboration Tools` — リポジトリ横で決定事項やプロトタイプを扱う Noodles が、招待制の技術プレビューになった。（利用条件: 招待制（一部機能は AI credits 付き Copilot プランが必要な場合あり））
- **12/15** [Dependabot version updates を REST API で起動可能に](https://blog.github.com/changelog/2026-12-15-trigger-version-updates-from-the-dependabot-api-ga/) `GA` `Supply Chain Security` — Dependabot の version updates を REST API から起動し、ジョブの状態や作成された PR を確認できるようになりました。（利用条件: github.com の全プラン）
- **12/15** [パッケージファイアウォールが Python パッケージに対応](https://blog.github.com/changelog/2026-12-14-package-firewall-now-supports-pypi-packages/) `プレビュー` `Supply Chain Security` — パッケージファイアウォールが PyPI の Python パッケージもポリシーで検査・ブロックできるようになりました。（利用条件: GitHub Enterprise Cloud（データレジデンシー含む））
- **12/11** [Issue ステータスとリポジトリボードのプレビュー改善](https://blog.github.com/changelog/2026-12-10-issue-statuses-and-repository-boards-public-preview-improvements-public-preview/) `改善` `Projects and Issues` — プレビュー中の issue ステータスとリポジトリボードに、プロジェクトのステータスとの同期設定や列の非表示などが追加されました。
- **12/11** [Copilot でプログラム的なツール呼び出しがプレビュー](https://blog.github.com/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/) `プレビュー` `Copilot` — モデルが短い JavaScript プログラムでツール呼び出しをまとめて実行できる機能が、VS Code などでプレビュー公開されました。（利用条件: 全 Copilot プラン（既定は無効。Business / Enterprise は組織ポリシーに従う））
- **12/11** [GitHub Desktop 4.0 公開、アカウント別コミットに対応](https://blog.github.com/changelog/2026-12-10-github-desktop-4-0-account-aware-authorship-and-copilot-assisted-commits-ga-ga/) `GA` `Client Apps` — GitHub Desktop 4.0 が公開され、アカウントごとのコミット名・メール設定と、Copilot による変更の自動分割コミットが追加されました。（利用条件: Copilot 機能は全 Copilot プラン（Desktop 本体は無料））
- **12/10** [GitHub Copilot app で Office ファイルを扱うプレビュー](https://blog.github.com/changelog/2026-12-09-create-and-edit-word-excel-and-powerpoint-files-in-the-github-copilot-app/) `プレビュー` `Copilot` — GitHub Copilot app で Word・Excel・PowerPoint ファイルを扱うパブリックプレビューが始まりました。（利用条件: Individuals は既定で有効、Business / Enterprise は既定で無効（ポリシーで管理））
- **12/10** [Copilot コードレビューのコメントを重大度で絞り込み可能に](https://blog.github.com/changelog/2026-12-09-filter-comments-by-severity-in-copilot-code-review-ga/) `GA` `Copilot` — Copilot code review のコメントを重大度で絞り込めるようになりました（全件・中以上・高のみ）。（利用条件: Copilot Pro / Pro+ / Max / Business / Enterprise）
- **12/9** [カスタム検出パターンの dry run 用 REST API が GA](https://blog.github.com/changelog/2026-12-08-manage-custom-pattern-dry-runs-via-rest-api/) `GA` `Application Security` — カスタム検出パターンを公開前に試し実行する REST API が GA になり、複数リポジトリでの一致件数を確認できるようになりました。（利用条件: GitHub Team / Enterprise で GitHub Secret Protection が有効な組織リポジトリ）
- **12/5** [請求先メールの確認機能が利用可能に](https://blog.github.com/changelog/2026-12-04-billing-contact-emails-need-verification/) `GA` `Account Management` — 請求先メールアドレスの確認機能が追加され、未確認の連絡先には Unverified バッジが付くようになりました。（利用条件: GitHub.com・GitHub Enterprise Cloud）
- **12/5** [Copilot 利用指標 API にユーザー別の PR 活動を追加](https://blog.github.com/changelog/2026-12-04-copilot-usage-metrics-api-adds-pull-request-activity-to-user-reports/) `改善` `Copilot` — Copilot 利用指標 API に、ユーザーごとの PR 作成・レビュー・マージ数が追加された。
- **12/5** [VS Code 1.145〜1.148 でブラウザ操作・Inbox などを追加](https://blog.github.com/changelog/2026-12-04-github-copilot-in-visual-studio-code-november-2026-releases/) `プレビュー` `Copilot` — VS Code 1.145〜1.148 で、ブラウザ操作・Inbox モード・チャット別ウィンドウなどが追加された（多くはプレビュー）。
- **12/4** [PR の Overview 画面が刷新プレビューに](https://blog.github.com/changelog/2026-12-03-pull-request-overview-page-improvements-nov-16-30-public-preview/) `プレビュー` `Collaboration Tools` — PR の Overview 画面が刷新プレビューになり、ブランチ更新やマージキュー操作がしやすくなった。
- **12/4** [Copilot コードレビューで依存関係の脆弱性・ライセンスを指摘](https://blog.github.com/changelog/2026-12-03-copilot-code-review-dependency-scans/) `プレビュー` `Copilot` — Copilot コードレビューが、PR で追加される依存関係の脆弱性とライセンス違反を指摘するようになった（プレビュー・既定はオフ）。（利用条件: Copilot Business / Copilot Enterprise ほか）
- **12/4** [Issue のフォーカス型タイムラインがプレビューに](https://blog.github.com/changelog/2026-12-03-focused-issue-timeline-in-public-preview/) `プレビュー` `Projects and Issues` — Issue の画面で、コメントと主要な更新をまとめて見やすくする「フォーカス型タイムライン」がプレビューで提供された。（利用条件: GitHub.com 全プラン（GHES 非対応））
- **12/4** [Copilot に Azure DevOps・Trello など17サービスを接続可能に](https://blog.github.com/changelog/2026-12-03-connect-azure-devops-trello-cypress-and-more-to-copilot/) `プレビュー` `Copilot` — Copilot に Azure DevOps・Trello など17サービスの connector が追加された（プレビュー）。（利用条件: 全 Copilot プラン（Business / Enterprise は管理者の設定が必要））
- **12/4** [SHA-256 の Git リポジトリがパブリックプレビューに](https://blog.github.com/changelog/2026-12-03-sha-256-git-repositories-are-now-in-public-preview/) `プレビュー` `Collaboration Tools` — SHA-256 形式の Git リポジトリがパブリックプレビューになり、新規作成時に選べるようになった。既存リポジトリは SHA-1 のまま。
- **12/3** [AI usage API でモデル別のトークン数を取得可能に](https://blog.github.com/changelog/2026-12-02-per-model-token-breakdown-in-the-ai-usage-rest-api/) `改善` `Copilot` — AI クレジット利用 API で、モデル別のトークン数（入力・出力・キャッシュなど）を取得できるようになった。（利用条件: Copilot Business / Copilot Enterprise（管理者））

## 優先度 低（23 件）

モデルの追加・廃止、Enterprise Server だけの話、使っていないクライアント、細かい更新。タイトルだけ。

- 12/24 [Secret scanning に CrowdStrike・GoDaddy の検出を追加](https://blog.github.com/changelog/2026-12-23-secret-scanning-adds-crowdstrike-and-godaddy-detectors/) `改善` `Application Security`
- 12/23 [Secret scanning に Confluent の検出を追加](https://blog.github.com/changelog/2026-12-22-secret-scanning-adds-a-detector-for-confluent/) `改善` `Application Security`
- 12/23 [公開監視に汎用パターンの秘密情報アラートを追加](https://blog.github.com/changelog/2026-12-22-public-monitoring-adds-alerts-for-generic-patterns/) `改善` `Application Security`
- 12/22 [Claude Opus 5.6 / Sonnet 5.6 が Copilot で一般提供に](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/) `モデル` `Copilot`
- 12/21 [GPT-Ada が GitHub Copilot で限定プレビューに](https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/) `モデル` `Copilot`
- 12/19 [Copilot の一部モデルが 2026-12-18 に廃止](https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/) `廃止` `Copilot`
- 12/19 [Gemini Helium が GitHub Copilot で一般提供に](https://blog.github.com/changelog/2026-12-18-gemini-helium-in-github-copilot/) `モデル` `Copilot`
- 12/17 [Xcode 27.3 で GitHub Copilot が GA](https://blog.github.com/changelog/2026-12-16-github-copilot-in-xcode-now-in-stable-ga/) `GA` `Copilot`
- 12/17 [コードスキャンのアラートを REST API で agentic autofix に割当](https://blog.github.com/changelog/2026-12-16-assign-code-scanning-alerts-to-agentic-autofix-with-github-rest-api/) `改善` `Application Security`
- 12/16 [GHES のライセンスを REST API でダウンロード可能に](https://blog.github.com/changelog/2026-12-16-ghes-metered-license-apis-ga/) `改善` `Enterprise`
- 12/16 [Secret scanning に Datadog と Siemens の検出を追加](https://blog.github.com/changelog/2026-12-15-new-secret-scanning-alerts-for-datadog-and-siemens-ga/) `改善` `Application Security`
- 12/16 [Copilot の複数モデルが 2026年12月14日に廃止](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/) `廃止` `Copilot`
- 12/16 [Kimi K3.1 Pro が Copilot で利用可能に](https://blog.github.com/changelog/2026-12-15-kimi-k3-1-pro-is-now-available-in-github-copilot/) `モデル` `Copilot`
- 12/16 [GitHub Enterprise Server 3.23 が一般提供開始](https://blog.github.com/changelog/2026-12-15-github-enterprise-server-3-23-ga/) `GA` `Enterprise Management Tools`
- 12/13 [Copilot SDK と CLI で decision models がプレビュー](https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/) `プレビュー` `Copilot`
- 12/12 [GPT-6.3 Astra を GitHub Copilot で提供開始](https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/) `モデル` `Copilot`
- 12/11 [npm パッケージへの組織アクセスを確認・削除可能に](https://blog.github.com/changelog/2026-12-10-view-and-remove-organization-access-to-your-npm-packages/) `改善` `Supply Chain Security`
- 12/9 [Lightfield のシークレット検出を追加、Google の誤検出を削減](https://blog.github.com/changelog/2026-12-08-secret-scanning-adds-lightfield-cuts-google-false-positives-ga/) `改善` `Application Security`
- 12/5 [リポジトリのコードカバレッジ表示がプレビューに](https://blog.github.com/changelog/2026-12-04-repository-code-coverage-view-is-now-in-public-preview/) `プレビュー` `Application Security`
- 12/4 [CodeQL 2.27.5/2.27.6 で検出を追加、JDK を更新](https://blog.github.com/changelog/2026-12-04-codeql-2-27-5-6-improves-precision-and-updates-bundled-jdk/) `改善` `Application Security`
- 12/1 [Claude Opus 4.8 (fast) が Copilot で廃止](https://blog.github.com/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026/) `モデル` `Copilot`
- 12/1 [JetBrains 向け Copilot に自動化・モデル選択などを追加](https://blog.github.com/changelog/2026-11-30-automation-and-more-in-github-copilot-for-jetbrains/) `その他` `Copilot`
- 12/1 [npm: 複数パッケージを 1 回の 2FA 承認でまとめて公開](https://blog.github.com/changelog/2026-11-30-npm-batch-approval-releases-for-staged-packages/) `その他` `Supply Chain Security`
