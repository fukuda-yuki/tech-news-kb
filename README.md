# tech-news-kb

技術系ブログや Changelog の RSS/Atom を毎日集め、Claude API で日本語要約・分類して Markdown に保存し、カテゴリ別一覧・索引・全文検索つきの静的サイトとして公開するナレッジベースです。

サイト：https://fukuda-yuki.github.io/tech-news-kb/

## できること

- 毎日 06:00（日本時間）に、`config/feeds.yml` のフィードから新しい記事を集め、日本語の要約・要点・分類をつけて `content/articles/` に保存します
- GitHub の [Discussions](https://github.com/fukuda-yuki/tech-news-kb/discussions) に、読みやすい一覧を自動で作ります
  - **リリースノート**（月ごと）：GitHub の更新情報を 1 件ずつ、優先度（高・中・低）と短い要約、期日、利用条件つきで並べます
  - **技術記事**（週ごと）：Qiita、Zenn、スライドなどで話題になっている記事を、話題ごとに新しい順で並べます。⭐ はおすすめです
- サイトでは、新着一覧、カテゴリ別・技術別・ソース別・月別の一覧、索引、記事ページを見られます
- トップページの検索欄で全文検索ができ、カテゴリ・技術・ソースで絞り込めます
- 記事について質問したいときは、このリポジトリを Claude Code で開いて聞きます。収集した記事を根拠に、元記事の URL つきで答えます

## 日々の使い方

### フィードを足す・止める

`config/feeds.yml` に `id`（英小文字とハイフン）・`name`（サイトに出るソース名）・`url` を足します。一時的に止めるときは `enabled: false` にします。新しいフィードは、足した日から 7 日前までの記事を取り込みます。

### 技術タグを足す

要約のときに「リストにはないが重要そうな技術名」が見つかると、`state/tag-candidates.json` に件数つきで記録されます（自動では追加しません）。件数が増えてきたものを `config/taxonomy.yml` の `technologies` に足すと、次に集めた記事から使われます。表記ゆれは `aliases` に書くと正式名にそろいます。

### 優先度や「おすすめ」の付け方を直す

AI が読む基準は、平易な日本語で次の 2 つに書いてあります。「これは高ではない」「この話題はもっと拾いたい」と感じたら、ここの言葉を直します（Claude Code に感想を伝えれば直します）。直した内容は次に集めた記事から効きます。保存済みの記事にも当てはめたいときは、Actions → `update` → Run workflow で `rejudge` を選ぶと、直近 31 日ぶんを判定し直します（その件数ぶんの API 利用がかかります）。

- `config/priority.yml`：リリースノートの 高・中・低 の基準と、関心の高い話題
- `config/priority-articles.yml`：技術記事の話題の一覧、おすすめ・要約つき・一行だけ の基準

### 手動で動かす

GitHub の Actions → `update` → Run workflow で、すぐに収集から Discussions の更新、公開まで動きます。

### 費用

要約 1 回の上限は 300 件です（`feeds.yml` の `max_items_per_run`）。目安は、リリースノートが月 0.1 ドル未満、技術記事が月 1 ドル前後です（既定のモデルの場合）。使った分は Claude Console の Cost ページで確認できます。クレジットを使い切った月は要約が止まり、残りは次の回に回ります。

## セットアップ

1. Actions secret に `ANTHROPIC_API_KEY` を登録する（Max プランの月額 API クレジットをリンクした Console 組織のキー。この用途専用のキーが望ましい）。未登録のまま動くと、収集の段階で「ANTHROPIC_API_KEY が設定されていません」と出て止まります
2. Settings → Pages → Source を「GitHub Actions」にする（設定済み）
3. Actions から `update` ワークフローを手動実行して、動作を確認する
4. （任意）Discussions の一覧は、内容が変わった日に新しく作り直されます（番号と URL が変わり、作られるたびに GitHub の通知が届きます）。同じ Discussion を書き換える形にしたいときは、Discussions を読み書きできる個人のアクセストークンを Actions secret の `DISCUSSIONS_TOKEN` に登録します
5. （任意）モデルを変えたいときは Settings → Secrets and variables → Actions → Variables に `CLAUDE_MODEL` を置く

GitHub Free では Pages を使えるのは public リポジトリだけです。GitHub Pro 以上なら private のままサイトを公開できます。サイトは検索エンジンに載らない設定にしています（`noindex` と `robots.txt`）。

## 自動実行のしくみ

| ワークフロー | いつ動くか | やること |
| --- | --- | --- |
| `update` | 毎日 06:00、手動実行、`main` への変更 | 記事を集めて commit（毎日と手動のときだけ）→ Discussions の一覧を作り直す → サイトと検索の索引を作る → 公開 |
| `check` | PR を出したとき | テスト（pytest）とサイトのビルドが通るかを確かめる。公開はしない |

## 手元で試す

Claude API は呼ばず、ダミーの要約で `build/dry-run/articles/` に出力してサイトをプレビューします（`content/` と `state/` は変わりません）。Python 3.12 と Hugo が必要です。

```bash
pip install -r requirements.txt
python -m collector --dry-run
hugo server --config hugo.toml,hugo.dryrun.toml
```

`hugo server` では検索欄は動きません（検索の索引はビルドの後に作るため）。検索も試すときは Node.js を入れたうえで次のようにします：

```bash
npm ci
hugo --config hugo.toml,hugo.dryrun.toml --baseURL http://localhost:8765/ -d build/serve
npx pagefind --site build/serve
python -m http.server 8765 --directory build/serve
```

テストは `python -m pytest` で動きます。Claude API の呼び出しはモックなので、API キーはいりません。

## 構成

```text
.
├── CLAUDE.md                 # Claude Code 向けの指示
├── docs/requirements.md      # 要件定義（迷ったらここが正）
├── config/
│   ├── feeds.yml             # 収集対象のフィード
│   ├── taxonomy.yml          # カテゴリと技術タグの定義
│   ├── priority.yml          # リリースノートの優先度の基準
│   └── priority-articles.yml # 技術記事の話題と扱いの基準
├── collector/                # 収集・要約と、Discussions の一覧を作るスクリプト（Python）
├── tests/                    # pytest
├── content/articles/         # 記事の Markdown（自動生成。これが正本）
├── layouts/, assets/         # Hugo テンプレートと CSS
├── state/                    # 取り込み開始日、タグ候補、保存しないと決めた記事（自動生成）
├── hugo.toml                 # サイトの設定（hugo.dryrun.toml は手元の試し用）
├── package.json              # 検索（Pagefind）のバージョン固定
└── .github/workflows/        # update.yml（収集・公開）と check.yml（PR の確認）
```
