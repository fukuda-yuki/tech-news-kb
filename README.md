# tech-news-kb

技術系ブログや Changelog の RSS/Atom を毎日集め、Claude API で日本語要約・分類して Markdown に保存し、カテゴリ別一覧・索引・全文検索つきの静的サイトとして公開するナレッジベースです。

## 状態

collector（フィードの収集・要約・Markdown 出力）、Hugo サイト（新着、カテゴリ・技術・ソース・月別の一覧、索引、記事ページ）、トップページの全文検索（Pagefind。カテゴリ・技術・ソースで絞り込み可）、毎日の自動実行と公開（GitHub Actions）まで実装済みです。実装は `docs/requirements.md` と `CLAUDE.md` をもとに Claude Code で進めます。

ためしに動かす（Claude API は呼ばず、ダミーの要約で `build/dry-run/articles/` に出力し、サイトをプレビューします）：

```bash
pip install -r requirements.txt
python -m collector --dry-run
hugo server --config hugo.toml,hugo.dryrun.toml
```

`hugo server` では検索欄は動きません（検索の索引はビルド後に作るため）。検索も試すときは Node.js を入れたうえで次のようにします：

```bash
npm ci
hugo --config hugo.toml,hugo.dryrun.toml --baseURL http://localhost:8765/ -d build/serve
npx pagefind --site build/serve
python -m http.server 8765 --directory build/serve
```

## 構成

```text
.
├── CLAUDE.md                 # Claude Code 向けの指示
├── docs/requirements.md      # 要件定義
├── config/
│   ├── feeds.yml             # 収集対象のフィード
│   └── taxonomy.yml          # カテゴリと技術タグの定義
├── collector/                # 収集・要約スクリプト（Python）
├── content/articles/         # 記事の Markdown（自動生成）
├── layouts/                  # Hugo テンプレート
├── state/                    # タグ候補などの状態ファイル
├── hugo.toml
└── .github/workflows/update.yml
```

## セットアップ

自動実行は `.github/workflows/update.yml` です。毎日 06:00（日本時間）に記事を集めて commit し、サイトを作り直して公開します。`main` に変更を入れたときは、収集はせずサイトだけ作り直します。

1. Actions secret に `ANTHROPIC_API_KEY` を登録する（Max プランの月額 API クレジットをリンクした Console 組織のキー）。未登録のまま動くと、収集の段階で「ANTHROPIC_API_KEY が設定されていません」と出て止まります
2. Settings → Pages → Source を「GitHub Actions」にする
3. Actions から `update` ワークフローを手動実行して、動作を確認する
4. （任意）モデルを変えたいときは Settings → Secrets and variables → Actions → Variables に `CLAUDE_MODEL` を置く

GitHub Free では Pages を使えるのは public リポジトリだけです。GitHub Pro 以上なら private のままサイトを公開できます。
