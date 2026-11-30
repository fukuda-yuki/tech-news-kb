# 要件定義: tech-news-kb

最終更新: 2026-12-01

## 1. 目的

- 技術ニュースを「流れていく通知」で終わらせず、あとから探せる知識として貯める
- カテゴリ別・技術別にたどれて、キーワードで検索できるようにする
- ログインなしで、どの端末のブラウザからでも見られるようにする

## 2. スコープ

### やること

- RSS/Atom フィードを毎日収集する
- Claude API で日本語要約と分類を行う
- 記事ごとに Markdown として保存する（このリポジトリが正本）
- 静的サイトを作る：新着一覧、カテゴリ別・技術別・ソース別・月別の一覧、索引（Index）、全文検索、記事ページ
- GitHub Actions で自動更新し、GitHub Pages で公開する

### やらないこと

- 技術ごとのまとめページ
- Web 上での質問応答（認証が必要になるため）。質問は Claude Code でこのリポジトリを開いて行う（§9）
- ログインやアクセス制御
- 記事本文の保存、全文翻訳の公開
- 旧システム（GitHub Issue に登録していた仕組み）からのデータ移行（必要になったら別途検討）

## 3. 全体構成

```text
GitHub Actions（毎日 06:00 JST）
  collect : config/feeds.yml → フィード取得 → 重複除外 → Claude API（要約・分類）
            → content/articles/**/*.md を commit
  build   : Hugo でサイト生成 → Pagefind で検索インデックス生成
  deploy  : GitHub Pages
```

| 役割 | 採用技術 | 理由 |
| --- | --- | --- |
| 収集スクリプト | Python 3.12 | フィード処理・LLM 呼び出しのライブラリが揃っている |
| LLM | Claude API（anthropic Python SDK） | Max プランの月額 API クレジットで回せる |
| サイト生成 | Hugo | タクソノミー機能でカテゴリ別・タグ別の一覧と索引ページを自動生成できる |
| 検索 | Pagefind | ビルド時にインデックスを作るクライアントサイド検索。サーバー不要で日本語に対応 |
| ホスティング | GitHub Pages | Actions から直接デプロイできる |

## 4. 収集

- 対象フィードは `config/feeds.yml` で管理する。項目は `id` / `name` / `url` / `enabled`
- 1 回の実行で要約する記事数に上限を設ける（既定 50 件、設定で変更可）。超えた分は次回に回す
- 初回やフィード追加時は、直近 7 日分だけ取り込む（設定で変更可）
  - 実装（仮決め）：フィードを初めて処理したときに「その時点 − 7 日」を `state/feeds.json` に記録し、それより古い記事は以後も取り込まない
- 重複判定
  - URL を正規化（`utm_*` などの追跡用クエリ、末尾スラッシュ、フラグメントを除去）
  - 正規化 URL の SHA-256 の先頭 12 桁を記事 ID とする
  - 同じ ID のファイルが既にあればスキップする
- 要約の入力
  - フィードの `content` / `summary` を使う
  - 短すぎる場合（目安 500 文字未満）は記事ページを取得して本文を抽出する
  - 取得した本文はメモリ上でのみ使い、リポジトリには保存しない
- 取得時のマナー：User-Agent を明示し、同一ホストへの連続アクセスは間隔を空け、タイムアウトを設定する

## 5. 要約・分類（Claude API）

- モデルは環境変数 `CLAUDE_MODEL` で指定する（既定 `claude-haiku-5-5`）
- 出力は JSON スキーマで固定する（structured outputs または tool use）。項目は次のとおり

| 項目 | 内容 |
| --- | --- |
| `title_ja` | 日本語タイトル（原題が日本語ならそのまま） |
| `summary_ja` | 日本語の要約 3〜5 文。自分の言葉で書き直し、直訳や長い引用はしない |
| `key_points` | 要点。最大 3 つ |
| `category` | `config/taxonomy.yml` の `categories` から 1 つ |
| `technologies` | `config/taxonomy.yml` の `technologies` から最大 5 つ |
| `new_technology_candidates` | リストにないが重要そうな技術名（任意） |

- ソース（どのブログか）はフィード定義から決め、LLM には判定させない
- リストにない値が返ってきたら除外してログに残す。別名（`aliases`）は正式名に置き換える
- `new_technology_candidates` は `state/tag-candidates.json` に件数つきで記録するだけにして、自動では追加しない（タグの乱立を防ぐため。追加は人が `taxonomy.yml` を編集して行う）
- エラー時
  - その記事はスキップする。ファイルを作らないので、次回の実行で自動的に再試行される
  - クレジット不足などで連続して失敗したら、その回の LLM 呼び出しを打ち切り、成功した分だけ commit する
- 認証は Actions secret `ANTHROPIC_API_KEY`（Max プランの月額 API クレジットをリンクした Console 組織のキー）。この用途専用のワークスペースとキーを作るのが望ましい
- Claude API は Python スクリプトから anthropic SDK で直接呼ぶ。Claude Code GitHub Action（`anthropics/claude-code-action`）は月額 API クレジットの対象外なので、要約処理には使わない

## 6. データ形式

パス：`content/articles/YYYY/MM/<記事ID>.md`（`YYYY/MM` は記事の公開日、JST）

```markdown
---
title: "日本語タイトル"
original_title: "Original Title"
source_url: "https://example.com/post"
feed_id: "github-blog"
date: 2026-11-30T09:00:00+09:00
collected_at: 2026-12-01T06:00:00+09:00
categories: ["新機能・アップデート"]
technologies: ["GitHub Copilot", "VS Code"]
sources: ["GitHub Blog"]
model: "claude-haiku-5-5"
---

要約（3〜5 文）

## 要点

- 要点 1
- 要点 2

[元記事を読む](https://example.com/post)
```

- Hugo では front matter の `url` が予約語なので、元記事の URL は `source_url` に入れる
- `date` は記事の公開日時。フィードに日時がなければ収集日時を使う
- `categories` / `technologies` / `sources` は Hugo のタクソノミーとして設定する

## 7. サイト

- トップ：新着順の記事一覧（ページング付き）と検索ボックス
- 一覧ページ：カテゴリ別 / 技術別 / ソース別 / 月別
  - 仮決め：月別は `content/articles/YYYY/MM/` を Hugo のセクションにして作る（collector が年・月の `_index.md` を置く）
  - 仮決め：公開日が未来の記事（Insiders のリリースノートなど）も、収集済みなら表示する（`buildFuture = true`）
- 索引（Index）ページ（仮決め）
  - 技術タグを A→Z、五十音の順に並べ、各タグの記事件数と一覧ページへのリンクを置く
  - 同じページにカテゴリとソースの一覧も置く
- 記事ページ：タイトル、公開日、ソース、カテゴリ、技術タグ、要約、要点、元記事へのリンク
- 検索（Pagefind）
  - `<html lang="ja">` を指定する
  - 記事ページの本文を検索対象にし、ヘッダーやナビゲーションは `data-pagefind-ignore` で除外する
  - カテゴリ・技術・ソースで絞り込めるようにする（Pagefind の filters）
- デザイン：シンプルで軽く、スマホでも読める。外部 CDN に依存しない
- 検索エンジンにはインデックスさせない（`noindex` メタタグと `robots.txt`）。仮決め

## 8. 自動実行とデプロイ

- ワークフローは `.github/workflows/update.yml` の 1 本にまとめる
  - トリガー：`schedule`（`0 21 * * *` = 毎日 06:00 JST）、`workflow_dispatch`、`main` への push
  - ジョブ：`collect`（schedule と dispatch のときだけ）→ `build`（hugo → pagefind）→ `deploy`（actions/deploy-pages）
  - 1 本にまとめる理由：`GITHUB_TOKEN` で行った push は別のワークフローを起動しないため
  - permissions：`contents: write`（collect の commit）、`pages: write` と `id-token: write`（deploy）
  - `concurrency` で同時実行を防ぐ
  - 仮決め：`collect` が失敗した回（API キー未登録など）は `build` / `deploy` もしない。記事が 0 件でも `state/` が変われば commit する
  - 仮決め：モデルを変えたいときは Actions の Variables に `CLAUDE_MODEL` を置く（なければ既定のモデル）
  - 仮決め：Hugo のバージョンはワークフローの `HUGO_VERSION` で固定し、ローカルと揃える
- 仮決め：PR の確認用に `.github/workflows/check.yml` を別に置く（pytest とサイトのビルド。公開・commit はしない）。収集から公開までの流れは `update.yml` の 1 本のまま
- GitHub Pages：Settings → Pages → Source を「GitHub Actions」にする
- リポジトリの公開範囲：GitHub Free では Pages を使えるのは public リポジトリだけ。GitHub Pro 以上なら private リポジトリのままサイトを公開できる

## 9. 質問のしかた（実装はしない）

- Claude Code（ローカルまたは Web）でこのリポジトリを開いて質問する
- 回答のルールは `CLAUDE.md` に書いておく（`content/articles/` を検索し、根拠にした記事と元記事 URL を示す）

## 10. 運用とコスト

- Max プランの月額 API クレジットの範囲で回す想定。1 回の上限 50 件で歯止めをかける
- 消費は Claude Console の Cost ページで確認する
- クレジットを使い切った月は要約が止まる。止まっていた間の記事は、次回以降フィードに残っていれば再試行される（取り込み期間を過ぎた記事は取りこぼすことがある）

## 11. 受け入れ条件

- `--dry-run`（LLM を呼ばずダミーの要約を入れる）で Markdown が生成される
  - 仮決め：ダミー記事が本番の記事として commit されないよう、出力先の既定は `build/dry-run/articles/`（git 管理外）。`state/` も更新しない
- 同じフィードを 2 回処理しても、重複したファイルができない
- taxonomy にない値が返ってきても、Markdown には入らない
- `hugo` と `pagefind` がエラーなく完了し、カテゴリ・技術・ソース・月別の一覧と索引ページが生成される
- 日本語のキーワード（例：「エージェント」）で検索できる
- `workflow_dispatch` でワークフローを実行すると、GitHub Pages に反映される
- 単体テスト（pytest）：URL の正規化、記事 ID の生成、front matter の生成、taxonomy の検証。Claude API の呼び出しはモックにする

## 12. 未決事項（仮決めで進めてよい）

- 索引の形（§7 の案で仮決め）
- フィードの追加（初期値は `config/feeds.yml`）
- カテゴリと技術タグの初期リスト（`config/taxonomy.yml`）
- 検索エンジンから除外するかどうか
- 旧システムの Issue を取り込むかどうか
