# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

技術ニュースの RSS/Atom を毎日集め、Claude API で日本語要約・分類して Markdown に保存し、静的サイト（一覧・索引・全文検索）として公開するリポジトリ。

## 要件

- 要件は `docs/requirements.md` が正。迷ったらそこに戻る
- 要件と食い違う変更をするときは、先に `docs/requirements.md` を更新してから実装する
- 「やらないこと」（§2）に入っているものは作らない
- §12 の未決事項は仮決めで進めてよい。仮決めした内容は `docs/requirements.md` に「仮決め」と書いて残す

## 全体像

```text
config/feeds.yml ─┐
                  ├─ collector (Python) ─ Claude API ─→ content/articles/YYYY/MM/<id>.md
config/taxonomy.yml┘        │                              │
                            └→ state/tag-candidates.json   ├→ Hugo → public/ → Pagefind → GitHub Pages
config/priority*.yml ─（優先度・話題の基準を AI に渡す）    └→ collector.digest → GitHub Discussions
```

- collector がこのリポジトリの Markdown を作り、それが正本。サイトは Markdown から毎回まるごと生成する
- 重複判定はファイルの有無だけで行う：正規化 URL の SHA-256 先頭 12 桁が記事 ID。LLM が失敗した記事はファイルを作らないので、次回自動で再試行される
- `categories` / `technologies` / `sources` は Hugo のタクソノミー。一覧ページと索引はここから生成される。`sources` はフィード定義から決め、LLM には判定させない
- `aliases` は collector 側で正式名に置き換えてから front matter に書く
- Discussions の一覧（リリースノートは月ごと、技術記事は週ごと）も Markdown の front matter から毎回作り直す。形は `docs/requirements.md` §13。優先度や話題の基準は `config/priority.yml` と `config/priority-articles.yml` に日本語で書いてあり、オーナーの感想を受けて直すのはここ（個別の記事ごとの決まりは足さず、判断の軸の言葉を直す）
- ワークフローは `.github/workflows/update.yml` の 1 本（collect → digest / build → deploy）。`GITHUB_TOKEN` の push は別ワークフローを起動しないため分けない。PR の確認だけは `check.yml`（pytest とサイトのビルド）で別に回す。2 つの `HUGO_VERSION` は揃える

## 実装の進め方

次の順で、各段階を動く状態にしてから先へ進む。

1. collector（Python）：`config/feeds.yml` の読み込み → フィード取得 → 重複除外 → 要約・分類 → Markdown 出力。`--dry-run` で LLM なしでも動くようにする
2. Hugo サイト：レイアウト、各一覧、索引、記事ページ
3. Pagefind による検索
4. GitHub Actions（`.github/workflows/update.yml`）
5. テスト（pytest）と README の更新

## 決まりごと

- Python 3.12。依存は `requirements.txt` で管理する
- Claude API は anthropic Python SDK を使う。モデルは環境変数 `CLAUDE_MODEL` から読む
- API キーをコード、ログ、commit に出さない
- Hugo の front matter では `url` が予約語なので、元記事の URL は `source_url` に入れる
- 記事本文はリポジトリに保存しない。要約は原文の直訳にしない
- 分類は `config/taxonomy.yml` の値だけを使う。リストにない値は捨て、技術名の候補は `state/tag-candidates.json` に記録するだけにする
- テストでは Claude API の呼び出しをモックにする
- ライブラリや GitHub Actions の使い方は、書く前に最新のドキュメントで確認する

## よく使うコマンド

Windows では `python` / `pytest` を `.venv/Scripts/python` / `.venv/Scripts/python -m pytest` に読み替える。

- `pip install -r requirements.txt`
- `python -m collector --dry-run`：LLM を呼ばずダミー要約で `build/dry-run/articles/` に出力（`state/` は更新しない）。`--feed <id>` で 1 フィードだけ、`--limit N` で件数上限
- `python -m collector`：本番。`ANTHROPIC_API_KEY` が必要。`content/articles/` と `state/` を更新する
- `python -m collector --rejudge all`：新しい記事は集めず、直近 31 日に取り込んだ Discussion 向けの記事を、今の基準で要約・判定し直す（`releases` / `articles` だけも可。API を件数ぶん呼ぶ）
- `python -m collector.digest --dry-run --articles build/dry-run/articles`：Discussion の本文を `build/digest/` に書き出す（GitHub には送らない）。`--dry-run` なしは `GITHUB_TOKEN` と `GITHUB_REPOSITORY` が必要
- `pytest`（1 件だけ：`pytest tests/test_pipeline.py::test_second_run_creates_no_duplicates`）
- `hugo server --config hugo.toml,hugo.dryrun.toml`：dry-run の出力を重ねてプレビュー（`hugo.dryrun.toml` が `build/dry-run/articles` を `content/articles` にマウント）。`.claude/launch.json` の `hugo-dryrun` でも起動できる
- `hugo`：本番の記事だけでビルド
- `npm ci`：Pagefind（検索インデックス生成ツール、`package.json` でバージョン固定）を入れる
- `hugo && npx pagefind --site public`：本番と同じ手順でサイトと検索インデックスを作る
- 検索の確認：`hugo server` は Pagefind のインデックスを持たないので検索欄はエラーになる。サブパス込みで確かめるときは `hugo --config hugo.toml,hugo.dryrun.toml --baseURL http://localhost:8765/tech-news-kb/ -d build/serve/tech-news-kb && npx pagefind --site build/serve/tech-news-kb` の後、`.claude/launch.json` の `site-built` で `http://localhost:8765/tech-news-kb/` を開く

ワークフローの要点：
- `actionlint .github/workflows/update.yml` で書式を確かめる（winget の `rhysd.actionlint` で導入済み）
- `collect` は schedule と dispatch のときだけ。`build` は collect の commit（`needs.collect.outputs.sha`）を checkout する。collect が skipped だと既定では deploy まで飛ばされるので、`build` / `deploy` は `!cancelled()` と前のジョブの結果で条件を書いている
- Pages が有効でないと `actions/configure-pages` が失敗する

Pagefind の要点：
- 検索対象は記事ページだけ（`layouts/page.html` の `data-pagefind-body`）。絞り込みは `data-pagefind-filter` の「カテゴリ」「技術」「ソース」
- UI は Component UI（`layouts/home.html`）。`type="module"` のスクリプトからは置き場所を自動検出できないので、`<pagefind-config>` の `bundle-path` と `base-url` をサブパス込みで渡している

Hugo の要点：
- テンプレートは新方式（`layouts/baseof.html`, `home.html`, `page.html`, `section.html`, `taxonomy.html`, `term.html`, 部品は `layouts/_partials/`）。索引は `layouts/sakuin/section.html`
- 月別ページは `content/articles/YYYY/MM/` のセクション。collector が記事を書くときに年・月の `_index.md` も作る
- `.NET` の用語ページは `public/technologies/.net/` になる。`actions/upload-pages-artifact` は既定でドット始まりのフォルダを除くので、`include-hidden-files: true` が必要

collector の中身：`pipeline.py` が流れ全体、`fetch.py` が取得、`sites.py` が技術記事の本文と反応数（Qiita・Zenn は API）、`summarize.py` が Claude 呼び出し（structured outputs で JSON を固定。フィードの `digest` に応じて項目を足す）、`classify.py` が taxonomy と Discussion 用の項目の検証、`writer.py` が Markdown 出力、`state.py` が `state/*.json`、`digest.py` が Discussion の本文、`discussions.py` が GitHub の GraphQL API。

ローカル環境（Windows）：Python 3.12 は `py -3.12`、仮想環境は `.venv`（`py -3.12 -m venv .venv` で作成、`.venv/Scripts/python` で実行）。既定の `python` は 3.14 なので使わない。Hugo v0.170.1 は winget で導入済み。

## オーナーとの進め方

オーナーは内部の技術詳細を知らない前提で、最初の利用者でもある。

- オーナーが読むもの（返答、質問、Issue、PR、`docs/`）は平易な日本語で書く。識別子・コマンド・ファイル名は英語のまま
- 何ができるようになるかを先に書き、作り方は後に書く。技術用語には短い説明を添える
- 内部の設計判断はオーナーに戻さず自分で決め、何を選んだかを一行で報告する
- 長い作業では、何をしているかを節目ごとに一行で伝える。最後は「わかったこと・やったこと・次にやること（推奨 1 つと代替案）」で締める
- 頼まれていない変更は分けて報告する。決まったことと未決のことを分けて書く
- 失敗や確認できなかったことも報告する。同じ失敗を同じやり方で繰り返さない

### 自分で決めて進めてよいこと

元に戻せるものは確認せずに進める。

- git で戻せるリポジトリ内のファイル変更
- ブランチ作成、commit、push、PR 作成、そして自分の PR のマージ（チェックが通り、コンフリクトがなければ）。マージは revert できるよう **merge commit** で行う（`gh pr merge --merge --delete-branch`）。マージしたら返答で報告する
- このリポジトリの Issue、ラベル、マイルストーン
- 開発に必要なツールの導入（何を入れたかを報告する）

作業の流れ：`main` から `feat/...` や `chore/...` のブランチを切る → commit → push → `gh pr create` → CI が通ったら（CI がまだない間はコンフリクトがなければ）マージ → `main` を pull。

### 先に確認すること

- git で戻せないファイル削除、force push、履歴の書き換え
- お金がかかること、サービスやアカウントの登録（Anthropic Console のキー作成、Actions secret の登録を含む）
- 製品の方向を変える判断（スコープ、収集対象の大幅な変更、公開範囲）

### 提案

気づいたことは持ち帰る。1 回の返答で提案は 3 つまで。各提案は「何を・なぜ・どのくらいの手間か」。方向やスコープが変わる提案は Issue にして番号を報告する。

## 技術ニュースについて質問されたとき

- `content/articles/` を検索して答える
- 回答には、根拠にした記事のタイトルと元記事の URL（`source_url`）を付ける
- 収集した記事に見当たらないときはそう伝える。一般知識で補うときは、記事に基づく部分と区別する
