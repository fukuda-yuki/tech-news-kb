# CLAUDE.md

技術ニュースの RSS/Atom を毎日集め、Claude API で日本語要約・分類して Markdown に保存し、静的サイト（一覧・索引・全文検索）として公開するリポジトリ。

## 要件

- 要件は `docs/requirements.md` が正。迷ったらそこに戻る
- 要件と食い違う変更をするときは、先に `docs/requirements.md` を更新してから実装する
- 「やらないこと」（§2）に入っているものは作らない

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
- ライブラリや GitHub Actions の使い方は、書く前に最新のドキュメントで確認する

## よく使うコマンド

実装後に実際のコマンドに更新すること。

- `python -m collector --dry-run`
- `hugo server`
- `hugo && npx pagefind --site public`
- `pytest`

## 技術ニュースについて質問されたとき

- `content/articles/` を検索して答える
- 回答には、根拠にした記事のタイトルと元記事の URL（`source_url`）を付ける
- 収集した記事に見当たらないときはそう伝える。一般知識で補うときは、記事に基づく部分と区別する
