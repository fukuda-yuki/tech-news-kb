# 要件定義: tech-news-kb

最終更新: 2026-12-25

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
- 話題になっている技術記事（Qiita、Zenn、スライド、技術ブログ）も集める（§4）
- GitHub Discussions に一覧を作る：リリースノートは月ごと、技術記事は週ごと（§13）

### やらないこと

- 技術ごとのまとめページ
- Web 上での質問応答（認証が必要になるため）。質問は Claude Code でこのリポジトリを開いて行う（§9）
- ログインやアクセス制御
- 記事本文の保存、全文翻訳の公開
- 旧システム（GitHub Issue に登録していた仕組み）からのデータ移行（2026-12-25 に取り込まないと決めた。要約と分類の形が違い、全件を元記事から要約し直すことになるうえ、古い記事は元ページが消えていることがあるため）
- サイト側に優先度・話題・期間の絞り込みを入れること（2026-12-25 にやらないと決めた。Actions の作業時間は変わらず、得をするのは読むときだけのため）
- 技術記事だけ別のモデルで要約すること、反応の数（いいね、ブックマーク）をあとから更新すること（2026-12-25 にやらないと決めた）

## 3. 全体構成

```text
GitHub Actions（毎日 06:00 JST）
  collect : config/feeds.yml → フィード取得 → 重複除外 → Claude API（要約・分類・優先度）
            → content/articles/**/*.md を commit
  digest  : 記事の Markdown → GitHub Discussions の一覧を作り直す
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
  - `digest`：どの Discussion に載せるか。`releases`（リリースノート）/ `articles`（技術記事）。書かなければサイトだけに載る
  - `releases` は GitHub Changelog だけ。公式ブログ 4 つ（GitHub Blog、VS Code、.NET、Visual Studio）は `articles`（2026-12-25 に決定。試しに 10 件を一覧に入れて確かめた。読み物が中心で、関心の高い話題の一次情報が多い）
  - 公式ブログのように選んで購読しているフィード（`trending` でないもの）は、全記事をサイトに残す。「技術記事ではない」と判定された記事も捨てず、一覧では一行だけにする
- 技術記事は「話題になっているもの」だけを集める。話題かどうかは AI に判定させず、各サイトの数字で決める
  - Qiita と Zenn はトレンドのフィード。はてなブックマークの IT 分野の人気記事は、報道やまとめサイトを `exclude_hosts` で除く
  - スライド（Docswell、Speaker Deck）は、はてなブックマークが 10 以上か、タイトルに関心の高い言葉（`keywords`）を含むもの
  - これらのフィードは `trending: true` とし、公開日での足切りをしない（古い記事があとから話題になることがある）
  - はてなブックマークは RSS を 1 日 1 回だけ取得する（公式ヘルプは、ページの自動巡回を避けて RSS を使い、同じフィードは多くても 30 分おきにするよう求めている）
- 技術記事の本文と反応の数：Qiita と Zenn は API から取る。取れなければ記事ページから本文だけ取る。反応の数（いいね、ブックマーク）は取り込んだ時点のものを保存し、あとから更新しない
- 話題のフィード（`trending`）では、要約のときに「技術記事ではない」（報道、企業のお知らせ）と判定されたものは保存しない。毎日判定し直さないよう、ID を `state/skipped.json` に 60 日覚えておく
- 1 回の実行で要約する記事数に上限を設ける（300 件、設定で変更可）。超えた分は次回に回す
- 初回やフィード追加時は、直近 7 日分だけ取り込む（設定で変更可。フィードごとに `lookback_days` と `max_pages` で変えられる。GitHub Changelog は当月ぶんをそろえるため 25 日）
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

- Discussion に載せるフィード（`digest` があるもの）は、同じ 1 回の呼び出しで次の項目も返させる。基準は平易な日本語で `config/priority.yml`（リリースノート）と `config/priority-articles.yml`（技術記事）に書き、本文をそのまま LLM に渡す

| フィード | 項目 | 内容 |
| --- | --- | --- |
| リリースノート | `digest_title` | 一覧に出す短い日本語タイトル。いちばん影響の大きい点を出す |
| | `status` | GA / プレビュー / 改善 / 廃止 / 変更 / モデル / その他 |
| | `priority` | high / mid / low。軸は「読んだあとに、こちらが手を動かすことになるか」 |
| | `digest_summary` | 2 文まで、120 字以内。AI モデルの追加・廃止は空 |
| | `deadline` / `availability` | 期日（YYYY-MM-DD）と利用条件。記事に書いてあるときだけ |
| 技術記事 | `topic` | 話題を 1 つ（`config/priority-articles.yml` の `topics`） |
| | `level` | pick（おすすめ）/ normal（要約つき）/ brief（一行だけ）/ skip（技術記事ではない。保存しない。公式ブログでは brief に置き換える） |
| | | 公式ブログなど作り手の発表は、変更点が具体的なら normal 以上にする（手順や数字の検証がないことを理由に brief にしない） |
| | `about` / `digest_summary` | 何の話か 1 文（50 字以内）と、筆者の結論 3〜4 文（250 字以内） |
| 両方 | `priority_reason` | そう判定した理由（30 字以内）。Discussion には出さない |

- 候補にない値が返ってきたら無難な値（mid、その他、normal）に置き換える
- AI モデルの追加・廃止（`status` が「モデル」）は、返ってきた値にかかわらず low とし、要約を付けない
- 基準を直したあとは、保存済みの記事を判定し直せる：`python -m collector --rejudge releases|articles|all`（Actions では `update` を手動実行するときに `rejudge` を選ぶ）。直近 31 日に取り込んだ記事の本文を元記事から取り直し、要約と判定を書き直す。取り直せなかった記事は元のまま残す。自動では行わない
- ソース（どのブログか）はフィード定義から決め、LLM には判定させない。技術記事は記事の URL のホスト名から決める（Qiita、Zenn など。知らないサイトはフィード名）。一覧に出すサイト名（`site_name`）は、公式ブログではフィード名、話題のフィードではホスト名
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
- Discussion に載せる記事は、`model` のあとに次の項目が続く
  - 共通：`digest`（`releases` / `articles`）、`digest_summary`、`priority_reason`
  - リリースノート：`digest_title`、`status`、`priority`、`deadline`、`availability`、`products`（フィードに付いている製品名）
  - 技術記事：`topic`、`level`、`about`、`site_name`（表示用のサイト名）、`reactions`（例：`いいね 42・ストック 1`）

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
  - ジョブ：`collect`（schedule と dispatch のときだけ）→ `digest`（Discussions の更新）と `build`（hugo → pagefind）→ `deploy`（actions/deploy-pages）
  - 1 本にまとめる理由：`GITHUB_TOKEN` で行った push は別のワークフローを起動しないため
  - permissions：`contents: write`（collect の commit）、`discussions: write`（digest）、`pages: write` と `id-token: write`（deploy）
  - `collect` が失敗した回は `digest` も動かさない。`digest` が失敗しても `build` / `deploy` は続ける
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

- Max プランの月額 API クレジットの範囲で回す想定。1 回の上限 300 件で歯止めをかける
- 見積もり（Haiku 5.5、2026-12 の料金）：リリースノートは月 0.1 ドル未満、技術記事は月 900 件として 1 ドル前後。技術記事は要約に渡す本文を先頭 5,000 字と末尾 1,500 字に絞る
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

## 13. Discussions の一覧

経緯と見本は `docs/discussions-digest.md` と `docs/samples/` にある。

- 正本は記事の Markdown。Discussion は毎回 Markdown から作り直す表示で、人が本文に付けた印は引き継がない
- 配信元ごとには分けず、記事の性質で 2 種類に分ける

| | リリースノート | 技術記事 |
| --- | --- | --- |
| 単位 | 公開月ごとに 1 つ（`リリースノート 2026.12`） | 入った週（月〜日）ごとに 1 つ（`技術記事 2026.12.21 〜 12.27`） |
| 区切り | 週ごと、新しい週が上 | 話題ごと（`topics` の順） |
| 並び | 週の中は 高 → 中 → 低、それぞれ新しい順 | 話題の中は新しい順。同じ日の中は ⭐ が先 |
| 行の先頭 | 公開日 | この一覧に入った日 |
| 題名 | 一覧用の短い日本語タイトル | 元の題名のまま |
| 入るもの | GitHub Changelog | Qiita、Zenn、スライド、はてなブックマークの人気記事、公式ブログ 4 つ |
| 添えるもの | 種別と製品のタグ、期日、要約、利用条件 | ⭐（おすすめ）、サイト名、反応の数、「何の話」と要約。公開が 1 週間以上前なら公開日も |
| 最後 | — | 「一行だけ」の記事をまとめて並べる |

- 技術記事を週ごとにするのは、本文の上限（65,536 文字。2026-12-25 に実測）に 1 か月ぶんが収まらないため
- 本文は 60,000 文字までとする。超えるときは、古い記事から順に要約を省く（技術記事は一行だけにする）。記事そのものは消さない
- 毎回作り直すのは、今月（月初 3 日までは先月も）のリリースノートと、今週・先週の技術記事。内容が変わらなければ更新しない
- 既存の Discussion は、タイトルと本文に埋めた目印（`<!-- tech-news-kb:... -->`）で探す。目印のないものには触らない
- Actions のトークン（`discussions: write`）は Discussion を作成・削除できるが、本文の更新はできない（2026-12-25 に実測）。そのため内容が変わった日は、新しく作ってから古いものを消す。Discussion の番号と URL はその日に変わる
  - コメントが付いている古い Discussion は消さずに残す
  - 同じ Discussion を書き換え続けたいときは、Discussions を読み書きできる個人のトークンを secret の `DISCUSSIONS_TOKEN` に登録する（登録はオーナーが行う）
- カテゴリは「Announcements」（Variables の `DISCUSSION_CATEGORY` で変えられる）
- 通知のためのコメントは付けない。ただし作り直す方式では、新しい Discussion ができるたびに、リポジトリを Watch している人へ GitHub の通知が届く
- `python -m collector.digest --dry-run` で、GitHub に送らず本文を `build/digest/` に書き出せる
