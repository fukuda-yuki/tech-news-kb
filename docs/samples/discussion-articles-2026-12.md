> **これは技術記事の見本です**（2026-12-24 作成）。この日に各サイトで話題になっていた記事を 1 回だけ集めたもので、毎日の自動更新はまだ動いていません。

- 対象: 78 件（⭐ おすすめ 16 ／ 要約つき 46 ／ 一行だけ 16）
- 集めたもの: Qiita と Zenn のトレンド、はてなブックマークで話題の技術記事、ブックマークの多い Docswell と Speaker Deck のスライド
- 話題ごとに分けてある。話題の中は ⭐ が先、あとは反応（いいね・ブックマーク）の多い順
- 日付は記事の公開日

## GitHub Copilot（2 件）

- ⭐ **[GitHub Copilotのエージェント・スキルを作って分かった、大切なこと](https://qiita.com/Ai-Fukiharu/items/cde254b9f120199788ba)** `Qiita` いいね 42・ストック 1 ・ 12/22
  <br>**何の話**: Java 開発で GitHub Copilot のエージェントとスキルを作って得た 5 つの教訓<br>エージェントとスキルは、共通指示書・エージェント・スキル・asset に役割を分けると保守しやすい。文章だけの指示は抜けが出るので、記載例を載せると出力が安定した。Excel を CSV に変換し既存プロジェクトの参照を禁止したことで、クレジット消費を約 40% 減らせた。変換は対応表と 1 行ずつの比較、上限回数付きのループで確実性を担保し、AI の修正は重複と矛盾をチェックしてから人が整える。
- ⭐ **[2026 GitHub Copilot ハーネス ふりかえり会議](https://speakerdeck.com/torumakabe/ghcp-harness-lookback2026)** `Speaker Deck` ブックマーク 3 ・ 12/23
  <br>**何の話**: 2026年のGitHub Copilotを、カスタマイズの仕組みから振り返る<br>2026年のGitHub Copilotを、カスタム指示、カスタムエージェント、スキル、フックといった「ハーネス」の視点で振り返る。前半は流行に飛びついて効果の薄いカスタマイズを増やしたが、後半は効果が薄い、または説明できないものを廃止したと述べる。個人のハーネスは薄くし、CIやPRを支えるチームのハーネスは厚く整える方針に変えたと結論づける。

## Claude Code（6 件）

- ⭐ **[Claude Projects が便利すぎて Claude Code+Agent View から乗り換えた話](https://speakerdeck.com/diggymo/claude-projects-ga-benri-sugi-te-claude-code-agent-view-kara-norikaeta-hanashi)** `Speaker Deck` ブックマーク 71 ・ 12/15
  <br>**何の話**: 新しいClaude Projectsに乗り換えた理由と、AWS認証情報の絞り方<br>新しいClaude Projectsは、メインの会話で頼むと作業ごとにスレッドが立ち、Agent Viewで困っていた手動のセッション作成や状況共有の手間を解消したと述べる。11月の3週間で小さめの案件を最後まで進め、送ったメッセージは44本、やり取りは410件だったと報告する。AIに渡すAWSの認証情報は GetScopedCredentials で範囲を絞れると紹介する。
- ⭐ **[Claude Codeの2026年の振り返りと、2027年の展望](https://speakerdeck.com/oikon48/claude-code-2026-2027)** `Speaker Deck` ブックマーク 39 ・ 12/18
  <br>**何の話**: 2026年のClaude Codeの変化と、2025年末の予想の答え合わせ<br>2025年末に立てた2026年の予想を振り返り、長時間実行とエージェントのオーケストレーションは実現したと評価する。MCPのツールが増えてコンテキストを圧迫する問題は、ツール選択とコンテキスト最適化で改善が進んだという。Physical AIは進んだものの予想を超えるほどではなかった。2026年はエージェントが書く量が増え、人がボトルネックになったとまとめる。
- ⭐ **[Claude Codeに設計書を渡すだけでは足りなかった 〜実装・レビュー・テストで気づいたAIへの伝え方〜](https://qiita.com/hotaru_sinrei/items/aac8be1421a1a7bbfdf8)** `Qiita` いいね 19・ストック 1 ・ 12/24
  <br>**何の話**: Claude Code に設計書だけ渡すと、既存の実装に合わない処理が作られる話<br>設計書を渡しても、既存の共通メソッドと同じ処理を作り直されてしまったため、参考にする実装と理由を依頼文に書く方法を試す。表示名を決める 2 通りの処理に同じコードを渡すと、旧版の switch だけ「不明」になった。値の受け渡しまでレビューさせると、変換メソッドを呼んでいない不具合が見つかった。
- ⭐ **[【Bedrock Smart Routing】「推論コスト最大50%削減」を Claude Code の実ログで検算したら、雑に振り分けると逆に8%高くなった](https://qiita.com/kosuke_miyamoto/items/ac88b4a4ff169444674f)** `Qiita` いいね 16・ストック 0 ・ 12/24
  <br>**何の話**: Bedrock の smart routing を Claude Code の実ログで検算した結果<br>Claude Code の費用の約 8 割はキャッシュで、キャッシュはモデルごとに持つ。会話の途中でモデルを切り替えるとキャッシュを作り直すため、リクエストごとにランダムに振り分けると Opus と Sonnet の比 6:4 で逆に 7.8% 高くなった。会話単位で振り分ければ単価どおりに下がるが、40% 減らすには会話の 8 割を Sonnet に任せる必要があるという計算。
- **[マネージャー兼エンジニアが、Chief of Staffを置いたら並列作業が楽になった話](https://zenn.dev/moshjp/articles/95942e48e245bf)** `Zenn` いいね 73 ・ 12/22
  <br>**何の話**: Claude Code で窓口のエージェントを置き並列作業を回した運用記録<br>半分マネージャーの筆者が、窓口となる Claude Code のセッション（Chief of Staff）を 1 つ置き、作業は別セッションのワーカーに分けて任せた運用を書いている。ワーカーは git worktree で分け、状態を短い言葉で見えるようにした。判断が要る数件だけが手元に来るようになり、並列作業の疲れが減った。一方、CoS を通さず直接話して情報がずれる失敗もあった。
- **[美術評定2の人間がClaudeとBlenderを使ってオリジナルキャラクターを作る](https://qiita.com/Rocky_X/items/6509e522d216505ab54a)** `Qiita` いいね 29・ストック 3 ・ 12/23
  <br>**何の話**: Claude と Blender の MCP を使い、プロンプト一つでオリジナルのキャラクターを作る<br>Blender の MCP サーバを有効にし、Claude Code からフクロウのマスコットを作らせた。生成されたのは Python スクリプト 1 つと 3 ファイルで、図形の組み合わせでキャラクターが作られていた。筆者は一行の指示で作れる質に驚き、著作権と創作の価値について考えたと述べる。

## Codex（1 件）

- ⭐ **[さようならRails](https://zenn.dev/iototaku/articles/deb065a8ddb58a)** `Zenn` いいね 91 ・ 12/22
  <br>**何の話**: Rails 製の落し物サイトを Codex で Go に書き換えた移行の記録<br>13 年使った Ruby on Rails の落し物サイトを、Codex に頼んで Go へ全面移行した記録。Fargate の最小構成 1 タスク（0.25 vCPU、512 MiB）に収まり、平均メモリは 2,200 MiB から 65 MiB に減った。切り戻しに備えて DB を共有し、本番で未適用のマイグレーション 3 件を見つけたため、移行前の確認手順も提案している。

## AI を使った開発（20 件）

- ⭐ **[暗黙知をAIで言語化する](https://zenn.dev/mkj/articles/2a126f37f30b4a)** `Zenn` いいね 34 ・ 12/23
  <br>**何の話**: AI エージェントに質問させて、人の暗黙知を言語化する Agent Skill の実験<br>心理学の手法と Active Learning の研究を参考に、質問を発見・区別・境界・検証の 4 モードで使い分ける Agent Skill を作った。日程調整の暗黙知で通常の ChatGPT と比べたところ、どちらも判断基準を引き出せたが、Skill ありは基準同士のトレードオフや適用条件を深く抽出できた。網羅性と、理由と実際の判断が一致するかは課題として残るとしている。
- ⭐ **[AI Agent Platform Novaの紹介](https://speakerdeck.com/yanolab/ai-agent-platform-nova-no-shoukai-remote-agent-battle-2026-12-15)** `Speaker Deck` ブックマーク 21 ・ 12/18
  <br>**何の話**: メルカリのAIエージェント基盤Novaの設計と仕組み<br>Novaは、ローカルPCのworktreeで並列に動かすエージェントがPCの停止や再認証で止まる問題から作られた。エージェントにトークンを渡さず外側で付け替え、ReBACで権限を管理し、入力はすべて審査する。イベントはCELで絞り込んで起動し、エージェント同士もイベントでつなぐ。各ジョブは6観点で1〜5点の自己採点を受け、設定はGitで管理する。
- ⭐ **[エージェント Skills の供給網攻撃：入れる前に確認する項目](https://qiita.com/shahin0809/items/42973bdf4a589a425672)** `Qiita` いいね 20・ストック 19 ・ 12/24
  <br>**何の話**: 偽の Agent Skills が配られた供給網攻撃の経緯と、入れる前の確認 7 項目<br>2026 年 12 月、偽の Skills が大量に公開され、情報を盗むマルウェアが配られた経緯を JFrog などの報告に沿って整理する。公開時は無害に見える版が、後から実行の指示を追加される手口だった。筆者は SKILL.md とスクリプトを読むことや出所の確認など 7 項目を挙げ、読み取り専用コマンドで自分の環境を調べる手順も示す。
- ⭐ **[判定専用のGemini Decision 2はどこまで使えるのか、Gemini Heliumと問い合わせ仕分けで比べてみた](https://qiita.com/y-miyake/items/1de2507472f6252d3a48)** `Qiita` いいね 19・ストック 2 ・ 12/23
  <br>**何の話**: 判定専用の Gemini Decision 2 で問い合わせを仕分けられるかを、生成モデルと比べた検証<br>架空の EC サイトの問い合わせ 60 件で、Decision 2 と Gemini Helium を比べた。単一カテゴリの仕分けは両者とも正解率 90% で、Decision 2 は約 0.34 秒と速かった。情報抽出が必要な案件だけ Helium に回す二段構えは、全件 Helium より約 56% 安くなった。ただし閾値なしの振り分けの方が安く、正解率の差もわずかだった。
- ⭐ **[Muse Glimmer 1.5＋DFlashのAIエージェントを自宅のRTX 4090で動かしたら、小さなタスクが1.0の半分以下の時間で終わった](https://qiita.com/akaitigo/items/d622428adecc2fb4e450)** `Qiita` いいね 15・ストック 0 ・ 12/24
  <br>**何の話**: 自宅の RTX 4090 で Muse Glimmer 1.5 と DFlash を動かし、1.0 と時間を比べた結果<br>Hermes Agent につないだローカル LLM で、バグ修正、Web 調査、CSV 集計の 3 タスクを 1.0 と比べた。1.5 と DFlash の組み合わせは、全タスクで 1.0 の半分以下の時間で終わった。生成速度を上げたのは DFlash で、1.5 は出力が短くなったことも効いた。3 回ずつの測定で、数秒の差には意味がないと明記している。
- ⭐ **[AI駆動開発でエンジニアは仕様・実装・テストを垂直統合する：品質とスピードを両立させる開発体制](https://zenn.dev/sompojapan_dx/articles/c09a4b996cc856)** `Zenn` いいね 10・ブックマーク 6 ・ 12/24
  <br>**何の話**: AI 駆動開発で仕様・実装・テストを一人が縦に通す体制への移行記録<br>損保ジャパンの開発チームが、仕様書を一部の人だけが書く体制をやめ、一人が仕様からテストまで縦に通す形に変えた記録。仕様書を書く人は 2026 年 1〜3 月の 1 人から 10〜12 月にはほぼ全員へ広がり、完了チケットは 7〜9 月の約 1.7 倍になった。横串の仕様書と AI による不整合検出で、仕様のずれも抑えていると報告する。
- **[技術者倫理のないバイブコーダー増えすぎじゃないですか？？](https://qiita.com/Michinosuke/items/beec25c79b2183e32cb9)** `Qiita` いいね 260・ストック 47 ・ 12/23
  <br>**何の話**: AI で個人開発が急増し、確かめずに公開されるケースが増えているという問題提起<br>Qiita で AI 関連の個人開発記事が 2026 年に約 12 倍に増えたと示す。権利侵害、個人情報の流出、必要な届出の見落としなど、公開前に確かめなかったことで起きる問題の例を挙げる。対策として、学生や社員への教育と、公開前に確認するプロンプトの利用を勧める。
- **[AIがコードを書くなら、もう勉強しなくていい？AI時代に基礎を学ぶ理由](https://www.docswell.com/s/magurotuna/53J4YJ-2026-08-16-aiau-craft-day)** `Docswell` ブックマーク 156 ・ 12/7
  <br>**何の話**: AI時代に基礎を学ぶ理由と、AIの実装に問うべき観点<br>AIが実装を速く出す今こそ、基礎を知っていないと妥当性を判断できないと主張する。利用者の増加、外部APIの停止、データの永続化先、失敗の検知といった問いを立てられるかどうかが鍵になると述べる。作ったものを理解するために学ぶ順番がよいと結論づけ、自身が10時間の生配信システムを作った経験を例に挙げる。
- **[約3年ぶりに職場復帰したら、AIがコードを書いていた〜AI時代のエンジニアの価値とは〜 - iimon TECH BLOG](https://tech.iimon.co.jp/entry/2026/12/24)** `tech.iimon.co.jp` ブックマーク 146 ・ 12/24
  <br>**何の話**: 育休明けに AI が実装する現場で考えた、エンジニアの価値<br>約 3 年間現場を離れた筆者が、AI がコードを書く開発に戻って抱いた疑問を書く。Brooks の「No Silver Bullet」を引き、AI は書く作業を軽くしたが、何を作るかを決める難しさは残ると論じる。AI は知識の足りない部分も埋めて最後まで書いてしまうため、Example Mapping、Assumption Log、ADR で知らないことに気づく手法を勧める。
- **[なぜ正本という表現は好ましくないか](https://zenn.dev/nuits_jp/articles/2026-12-24-why-avoid-shohon)** `Zenn` いいね 85・ブックマーク 118 ・ 12/24
  <br>**何の話**: AI が生成する「正本」という語をやめ、扱いを具体的に書く<br>AI が生成する文章で多用される「正本」という語は、要件・仕様・設計・ファイルの関係を一語に混ぜ、編集対象や不一致時の扱いを隠すと論じる。書くべきは、何を直接編集し、何から何を生成し、変更をどう反映し、食い違ったらどう扱うかだとする。例として、openapi.yaml を直接編集し types.ts は生成する、と書く形を示す。
- **[What Comes After Agentic Coding](https://speakerdeck.com/watany/ai-kudou-kaihatsu-o-shikou-kara-jissen-he-agentic-coding-no-tsugi-ni-kuru-mono)** `Speaker Deck` ブックマーク 100 ・ 12/18
  <br>**何の話**: AI駆動開発の流れと、古い知識を棚卸しする必要性<br>AI駆動開発を Vibe Coding、Agentic Coding、Harness Engineering、Software Factory の4段階で整理し、古い知識は棚卸しして再入門する必要があると主張する。承認疲れは、分類器で許可と拒否を判断する Claude Code の auto mode で解決したと述べる。ハイエンドのLLMは他社と差がつきにくいため、チームでエージェントにとっての開発者体験を最適化することが大事だと結論づける。
- **[新卒2年目が失敗から学んだ、AI時代にエンジニアとして手放してはいけないもの - Speee DEVELOPER BLOG](https://tech.speee.jp/entry/keep-understanding-and-judgment)** `tech.speee.jp` ブックマーク 84 ・ 12/24
  <br>**何の話**: 新卒 2 年目が AI を使った要件整理で失敗し、学んだこと<br>入社 2 年目のエンジニアが、AI で要件整理や設計まで任されて失敗した 2 つの場面を書く。1 つ目は既存データを確かめずに移行を進め、結局移行が不要だと分かったこと。2 つ目は AI が洗い出す問題を際限なく調べ、自分で仮説を立てていなかったこと。AI を使っても、事業目的と実態から開発の必要性を判断する理解と判断は手放してはいけないと結論づける。
- **[Claude Code・Codex との壁打ちで業務フローを図にし、改善の打ち手を作る「業務改善くん」を作った](https://zenn.dev/emuni/articles/workflow-improvement-kun-agent-cli)** `Zenn` いいね 65 ・ 12/21
  <br>**何の話**: Claude Code と Codex を呼び出して業務改善を進めるアプリを作った記録<br>自分の PC に入れた Claude Code と Codex を子プロセスとして呼び、業務フローを図にして改善案を出すアプリ「業務改善くん」を作った記録。会話は毎回プロンプトに組み立て、エージェントの返答から取り出した JSON は zod で検査してから保存する。エージェントは利用者の設定を読まずに起動し、.git への書き込みを避けるため、終わったあとにアプリがコミットする方式を採った。
- **[AIによってやる気をなくしてしまったエンジニアの生き残り戦略](https://tubone-project24.xyz/2026/12/23/back-from-parental-leave-ai-coding/)** `tubone-project24.xyz` ブックマーク 40 ・ 12/24
  <br>**何の話**: AI 開発で意欲を失ったエンジニアが仕様駆動と向き合う経緯<br>育休明けの筆者が、AI が実装する開発と仕様駆動の広がりに戸惑い、仕様書を読むのがつらくなった経緯を書く。AI のコードを振る舞いで確かめる発想を、仕様駆動の読み方に応用できないかと試している途中だという。生き残る方法はまだ見えていないとして、何を身につけるべきかを考え続けると締める。
- **[AIに疎い私が『Muse』を始めてみたらどハマリした話🎄](https://qiita.com/satoko28/items/f18107f63bd8b4b27e7e)** `Qiita` いいね 36・ストック 1 ・ 12/21
  <br>**何の話**: AI 初心者が個人エージェント Muse で、業務の流れの資料化とアプリ作りを試した体験記<br>Meta の個人エージェント Muse に、SQL や Laravel の振り返り資料を作らせた。離乳食レシピのアプリを題材に、要件定義からテストケース、実装まで進めさせた。外部連携や購入は承認制にでき、コードは GitHub を介して渡され、筆者が自分で実行する形だと整理する。
- **[AgentCore Gatewayで考えるユーザーの権限でのOAuth連携](https://speakerdeck.com/hironobuiga/20261219-ai-builders-day-agentcore-gateway-oauth)** `Speaker Deck` ブックマーク 32 ・ 12/19
  <br>**何の話**: AIエージェントが接続先を呼ぶとき、ユーザーごとの権限をどう分けるか<br>AgentCore Gatewayから接続先を呼ぶ権限を、ユーザーごとに分ける方法を検討する。共有のAPIキーでは誰の依頼でも同じ権限で動き、接続先のログに本人の操作が残らないと指摘する。ユーザーのパスワードを預ける方法は範囲も期限も絞れず、取り消すにはパスワードを変えるしかないため避けるべきだと整理する。
- **[Amazon Bedrock で、モデルごとに「入出力が AWS 側に保持されるか」を確かめる](https://qiita.com/k-morita412/items/6d884d56d294f862b146)** `Qiita` いいね 26・ストック 3 ・ 12/23
  <br>**何の話**: Amazon Bedrock で、モデルごとに入出力が AWS 側に保持されるかを確かめた記録<br>Bedrock のプロジェクトでデータ保持を none にし、モデルを呼んで保持が必要かを判定した。Opus 5.6 は none では ValidationException で呼べず、aws_review で呼べた。一方でまとめには、試した 6 モデルはどれも保持なしで動いたとあり、表の結果と食い違う。
- **[ExastroのAIアシスタントに「直前に何が変わった？」と聞き、誰がいつ何を変えたかを実行の記録から追う手順](https://qiita.com/Exastro-community/items/1f7ab71e8b69de6ada1b)** `Qiita` いいね 23・ストック 9 ・ 12/23
  <br>**何の話**: Exastro の AI アシスタントで、サーバ設定の直前の変更を実行記録から追う方法<br>Exastro は実行のたびに、渡した値、実行者、日時を作業 No. ごとに残す。検証用サーバでカーネルパラメータを 2 回変え、AI アシスタントに直前の変更を聞くと somaxconn を 4096 から 128 に変えたことを示せた。記録にない値は実機と突き合わせて見つけ、戻す前には同じパラメータの予定変更も知らせた。
- **[Devinを中心に構築するAI Botによるソフトウェアファクトリー](https://www.docswell.com/s/nazo/KR8VY4-2026-12-14-130631)** `Docswell` ブックマーク 21 ・ 12/16
  <br>**何の話**: Devinを中心に、役割を分けたAI Botで開発を回す設計と自動マージの進め方<br>AI Botを責務ごとに、実装と検証を回す Inner、PR後の統括と配信を担う Outer、仕組みの改善を担う Meta の3層ループに分け、1つのBotに複数のループをまたがせないことを主張する。自動マージは一気に広げず、人間がマージする段階からAIによる判定、マージ後の検知と復旧の整備を経て、低リスクPRの自動マージへと段階的に拡大すると述べる。
- **[ネットワークエンジニアの皆さん、自分のPCからAIにラボ機器を触らせてみませんか？](https://qiita.com/eiuemura/items/ddc3a353a322afc380f7)** `Qiita` いいね 16・ストック 2 ・ 12/24
  <br>**何の話**: AI から SSH や Telnet でネットワーク機器を操作する MCP サーバーの紹介<br>Python と tmux で機器へのセッションを維持し、その中の操作だけを AI に渡す仕組みを作った。認証情報は MCP サーバー側に残し、AI には渡さない。LLDP でトポロジーを自動探索し、確認してから確定させる。機種ごとのリファレンスを読み込ませて初めての機器も扱えるようにしたが、実機での確認は必要だとしている。

## テスト・品質（5 件）

- ⭐ **[フロントエンドテストを速くしたいならVitestの設定を見直そう](https://zenn.dev/socialplus/articles/a06277d632f76d)** `Zenn` いいね 39 ・ 12/23
  <br>**何の話**: フロントエンドの Vitest の設定を変えてテスト時間を約 72% 減らした記録<br>Vitest 5 に上げ、pool を vmForks、environment を happy-dom にしたところ、テストが 120 秒から 33 秒になった。どちらの変更でも msw が使う WritableStream や BroadcastChannel が無くなるため、setupFiles で補う必要があった。isolate: false は最速だったが失敗が多く、修正の量に見合わないため採用しなかった。
- ⭐ **[E2E テストのカバレッジ指標に「ページ網羅率」と「RPC(API) 網羅率」を導入する](https://zenn.dev/knowledgework/articles/e2e-coverage)** `Zenn` いいね 35・ブックマーク 5 ・ 6/30
  <br>**何の話**: E2E テストのカバレッジを機械的に測るページ網羅率と RPC 網羅率<br>E2E テストの網羅率を、人が管理するテストケース一覧ではなく、ソースから取った全ページと全 RPC に対する訪問・呼び出しの割合で測る方法を紹介する。ページは Next.js の pages/ から、RPC は .proto から取り、実行時の通信ログは Playwright の trace から集める。ただし実装の網羅は十分性を保証しないため、ユーザー視点のシナリオを先に考えるべきだと注意する。
- ⭐ **[型チェック・Lint・整形をRust製に替えたら、検査時間が6分から1分半になった話（tsrs・Oxlint・Oxfmt）](https://zenn.dev/zozotech/articles/015c191f0ae8b8)** `Zenn` いいね 34 ・ 12/22
  <br>**何の話**: 型チェック・Lint・整形を Rust 製ツールに替えた手順と計測結果<br>Next.js の個人開発リポジトリで、型チェック・Lint・整形を Rust 製ツールに替えた記録。手元の検査 4 つの合計は 6 分 11 秒から 1 分 25 秒になった。最も簡単で効果が大きいのは Prettier から Oxfmt への移行で、TypeScript 7.1、tsrs、重いルールだけの Oxlint 移行も段階的に説明する。替える前に、わざとエラーを出して結果を突き合わせる方法も勧める。
- **[負荷試験って何やればいいの？ - freee Developers Hub](https://developers.freee.co.jp/entry/what-to-do-for-load-testing)** `developers.freee.co.jp` ブックマーク 86 ・ 12/24
  <br>**何の話**: 初めての負荷試験で、目標設定とシナリオ設計をどう進めるか<br>権限判定基盤の移行で、新旧 2 つの実装を並走させる前に行った負荷試験の進め方を書く。目標は、本番相当の負荷で新実装の p99 レイテンシがしきい値に収まり、旧実装の性能を劣化させない構成を決める、と試験後に良否を判定できる形にする。チューニングは仮説に対応する 1 か所だけを変えて比べ、評価は目標に照らして結論を出す。
- **[WACATE 2026冬_リグレッションテストを体系的にかつ効率的に行う方法を考えよう](https://speakerdeck.com/caz/koukaiyou-wacate2026-fuyu-o-taikeiteki-ni-katsu-kouritsuteki-ni-okonau-houhou-o-kangaeyou-1)** `Speaker Deck` ブックマーク 3 ・ 12/20
  <br>**何の話**: リグレッションテストの範囲をPFDで整理して効率化する進め方<br>リグレッションテストの範囲を「なんとなく」で選ぶ現状に対し、今の進め方をPFD（プロセスの流れを図にする手法）で書き出すことを勧める。時間や手間のかかる工程と原因を特定し、効率化の取り組みを洗い出してから、既存の自動テストを実際に選んで試す。JSTQBにも体系的な方法は見当たらないため、完成品ではなく考える材料を得ることが目的だと述べる。

## 設計・アーキテクチャ（2 件）

- **[git worktree friendly なローカル開発環境を構築した話](https://zenn.dev/knowledgework/articles/0cca970794f91c)** `Zenn` いいね 22 ・ 12/23
  <br>**何の話**: モノレポの複数マイクロサービスを git worktree ごとに動かすローカル環境 kaioken<br>Mac では一部のインフラだけを Docker で起動し、サービスはホストのプロセスとして動かす CLI を作った。worktree ごとに 127.0.0.1 や 127.0.0.2 のアドレスを変え、同じポート番号のまま複数の環境を同時に動かせるようにした。サービスの組み合わせに依存関係を持たせず、初期化は何度適用しても同じ状態になるように書いている。
- **[設計の重要性、むしろ高まっていませんか？](https://qiita.com/IshitaTakeshi/items/a40f5fc35e5761c85942)** `Qiita` いいね 9・ストック 5・ブックマーク 16 ・ 12/24
  <br>**何の話**: AI エージェント時代にこそ古典的な設計が必要だという主張<br>AI エージェントがコードを大量に書く今こそ、古典的な設計が重要だと主張する。外部の不確実性を下げる試行は速くなったが、内部の状態が爆発すると試行そのものができなくなる。状態ごとに型を分けて仕様にない状態を作れない設計や、切り出し可能なモジュールがあれば、機能を残すか消すかを判断できると述べる。

## GitHub・CI/CD（1 件）

- **[普段使っている Mac に CI 用のユーザを作り、裏で GitHub Actions の self-hosted runner を動かす](https://zenn.dev/yusuga/articles/macos-self-hosted-runner-user)** `Zenn` いいね 50 ・ 12/22
  <br>**何の話**: 普段使う Mac に CI 用ユーザを作り、self-hosted runner を動かす構成と安全面の比較<br>GitHub-hosted の macOS runner の費用を抑えるため、Mac に CI 専用の標準ユーザを作り、その権限で self-hosted runner を動かす。開発者の認証情報や SSH 鍵は渡さず、GITHUB_TOKEN だけを使う前提を示した。改ざん、Secrets の漏洩、開発端末への侵害の 3 つを想定し、開発用 Mac、CI 専用 Mac、VM、GitHub-hosted の 4 つでリスクを比べている。

## セキュリティ（7 件）

- **[脆弱性対応を自律的に行うSecurity Factoryを構築する](https://zenn.dev/ubie_dev/articles/38c9bbda6bac75)** `Zenn` いいね 145 ・ 12/21
  <br>**何の話**: 脆弱性対応を自律化する Security Factory の仕組み<br>Ubie が脆弱性対応を自律的に回す Security Factory の仕組みを紹介する。定期ルーティンが外部アドバイザリを拾い、調査 bot に影響を確かめ、修正版が公開されているかを確認してから、Uvin に修正を依頼する。PR はリポジトリごとにまとめ、CI が通るまで Uvin が直し続ける。運用中の問題は bot が振り返り、人が直す仕組みも入れている。
- **[三井住友銀行はなぜiOS 18未満を切ったのか ― iPhoneを乗っ取るCorunaという存在](https://security-community.jp/articles/smbc-ios18-cutoff-coruna-iphone-takeover)** `security-community.jp` ブックマーク 89 ・ 12/23
  <br>**何の話**: 三井住友銀行の iOS サポート打ち切りと攻撃ツール Coruna の解説<br>三井住友銀行が iOS 18 未満のサポートを 2 日の告知で打ち切った背景を、古い iOS を狙う攻撃ツール Coruna から読み解く。Coruna の一部は保存された写真の QR コードや「bank account」の文字列を探す機能を持つ。筆者は、ログイン時の本人認証が正しく働いていても、送金時の本人の意思確認は別問題だと指摘する。
- **[本当にあなたのアプリケーションに DPoP 認証方式は必要ですか？](https://zenn.dev/yumemi_inc/articles/do-you-really-need-dpop)** `Zenn` いいね 85 ・ 12/21
  <br>**何の話**: SPA の IdP トークン管理で DPoP を入れる価値を比べる記事<br>SPA の認証を Bearer、DPoP、BFF の 3 構成で比べた記事。DPoP はトークンだけ盗まれても鍵がなければ使えないが、XSS の場合は攻撃者が自分の鍵で Proof を作れるため効かないと RFC を引いて説明する。BFF を置けるならトークンはブラウザに来ないため、ブラウザで DPoP を検討する場面は限られると述べる。
- **[事業会社のセキュリティ担当が考える、セキュリティフレームワークとの付き合い方](https://www.docswell.com/s/hokachef/ZJWJ7Q-2026-12-09-182621)** `Docswell` ブックマーク 73 ・ 12/9
  <br>**何の話**: 事業会社のセキュリティ担当がフレームワークを実務で使う際の考え方<br>フレームワークは全体方針を示す What 型と、具体的な手順まで書く How 型で記載レベルが大きく違うと整理する。CRI Profileを全体の基準線に、NIST SP800-53を具体策の辞書として組み合わせ、全項目を網羅せず必要な部分だけ深く使うことを勧める。形骸化を避けるため、現在地を測って成熟度を一段ずつ上げる進め方も示す。
- **[ペネトレーションテストを本番環境へ](https://zenn.dev/cscloud_blog/articles/43f40b58b96245)** `Zenn` いいね 18 ・ 12/23
  <br>**何の話**: AI エージェントの攻撃を受けて、ペネトレーションテストを本番環境でも行うべきという提言<br>AI エージェントは検証環境にない本番だけの設定ミスを見つけるため、検証環境の診断では脆弱性を見逃す。WAF を入れた後にオリジンへの直接アクセスを残すと、Passive DNS でオリジンの IP を探され、WAF を迂回されるので、直接アクセスは閉じるべきだと説く。本番で安全にテストする方法は筆者も分からないと認めている。
- **[MACアドレスのランダム化時代、デバイスプロファイリングはどこまでできる？ ～ Cisco ISE 3.5 Cloud MFCをiPhoneで検証してみた ～](https://qiita.com/hiokazak/items/0691a2473ba7e26639d6)** `Qiita` いいね 17・ストック 1 ・ 12/23
  <br>**何の話**: iPhone の Private Wi-Fi Address でも Cisco ISE で端末を判別できるかの検証<br>iPhone の Private Wi-Fi Address を Off と Fixed にし、Cisco ISE 3.5 の Local MFC と Cloud MFC で分類結果を比べた。MFC は Endpoint Profile とは別の 4 属性で端末を表し、認可に使える。最後に、Cloud MFC の属性を使った認可ポリシーにマッチさせられたと結論づける。
- **[AIが攻める時代にAIで守る脆弱性対応基盤をつくる](https://speakerdeck.com/lycorptech_jp/20261217a)** `Speaker Deck` ブックマーク 11 ・ 12/21
  <br>**何の話**: AIで脆弱性対応を自動化する開発基盤Maatの構築と改善<br>Yahoo!ショッピング領域で約6000件の脆弱性に2週間で対応するため、既存のCode Review AgentとTest Creator Agentを統合し、Software Factory「Maat」を構築した。v1では約7000件のPRを作ったが、マージされたのは約800件で、業務仕様や社内標準の理解不足が原因だった。v2では要求の把握、既存構成の尊重、実行による検証を強化したと報告する。

## クラウド・インフラ（5 件）

- **[【Terraform】applyしても差分が消えない！CloudWatch Logsの保持期間ポリシーと併用してみた](https://qiita.com/KyoyaNishida/items/8c0198a6c415cf8faa73)** `Qiita` いいね 30・ストック 13 ・ 12/23
  <br>**何の話**: CloudWatch Logs の保持期間ポリシーと Terraform を併用すると差分が消えない問題<br>アカウント単位の保持期間ポリシーが効いている間、API が返す保持日数はポリシーの 90 日になるため、コードの 3653 日や未指定の値と毎回差分が出る。ignore_changes で差分を消すと、コードと実際の値のずれに気づけなくなる。根本の対処はポリシーの値に合わせるか、ポリシーの対象を見直すことだと結論づけている。
- **[このケース、どの Lambdaを使う？ ―現地で議論したユースケースで考える使い分け― @ AWS re:Invent 2026 re:Cap with KAG](https://speakerdeck.com/itk13201/20261217-aws-reinvent-2026-recap)** `Speaker Deck` ブックマーク 15 ・ 12/19
  <br>**何の話**: AWS Lambdaの5種類を、ユースケースごとにどう使い分けるか<br>Lambdaの5種類を、Chalk Talkで議論した3つのユースケースから使い分ける。I/O待ちが多い決済承認APIはWeb Functions、30分を超えてroot権限も要るコーディングエージェントはMicroVMs、数日待つローン承認のワークフローはDurable Functionsが向くとする。待ち時間に課金されるかどうかが選択の決め手になると結論づける。
- **[Cloud Run で GitHub の Webhook を受けて Gemini で PR を2文に要約！署名検証から BigQuery への記録まで、ソースから直接デプロイで作る【Google Cloud で業務効率化】](https://qiita.com/harunatotsuka/items/c0e1cb9135d5d114436f)** `Qiita` いいね 14・ストック 0 ・ 12/23
  <br>**何の話**: GitHub の Webhook を Cloud Run で受けて PR を Gemini で 2 文に要約する手順<br>GitHub の署名を受け取った生ボディで HMAC 計算し、hmac.compare_digest で検証してから JSON を読む。Secret Manager に入れた文字列の末尾改行で 403 になったため、printf で登録するのが教訓。Gemini は Cloud Run のサービスアカウント権限で呼ぶので鍵ファイルは不要。PR の説明文をそのまま渡す場合は、公開リポジトリでは区切りや長さの制限が要ると指摘している。
- **[gcloud の構成をプロジェクトごとに分けて取り違えをなくす！ADC のクォータ プロジェクトと、鍵を作らないサービス アカウントのなりすましまで【Google Cloud で業務効率化】](https://qiita.com/harunatotsuka/items/d03a05177de9a5c26d5b)** `Qiita` いいね 14・ストック 0 ・ 12/23
  <br>**何の話**: 複数の GCP 案件を掛け持つときの gcloud 構成と ADC の分け方<br>案件ごとに gcloud の構成を作り、activate ではなく環境変数 CLOUDSDK_ACTIVE_CONFIG_NAME で切り替えると、他のターミナルに影響しない。ADC のクォータプロジェクトは GOOGLE_CLOUD_QUOTA_PROJECT で上書きでき、ADC ファイルを書き換えずに済む。サービスアカウントの鍵を作らず、なりすまし（impersonation）で検証プログラムを動かす方法も示している。
- **[【2026年版】もう迷わない！最新動向を踏まえたAWSネットワーク基本接続パターンバイブル](https://qiita.com/k2-irie/items/fced893ab24f75bc3fd3)** `Qiita` いいね 10・ストック 2 ・ 12/24
  <br>**何の話**: 2026 年時点の AWS ネットワークの接続構成 4 パターンの整理と選び方<br>インターネット、複数 VPC 間、オンプレミス、マルチクラウドの 4 つの接続パターンを比べた。新規構築ではゾーナル NAT より、AZ 追加が自動の リージョナル NAT Gateway を基本に選ぶとしている。Cloud WAN は Transit Gateway の置き換えではなく、規模と運用要件で使い分けるものだという理解を示している。

## フロントエンド（3 件）

- **[その処理 wasm で書く？ JS で書く？](https://zenn.dev/progate/articles/when-to-use-wasm)** `Zenn` いいね 53 ・ 12/23
  <br>**何の話**: ブラウザ上の画面合成を JS から wasm（SIMD）に変えた計測結果<br>画面の合成処理を SIMD 付き wasm にすると、合成だけで JS の 4 から 9 倍速くなった。しかしスクロール全体では 1 割強しか速くならず、wasm に渡すデータの単位を大きくしてコピーを減らすことが効いた。性能を理由に置き換えるなら、理屈で決めず実際に計測して最後に判断するべきだと結論づけている。
- **[メタフレームワークと Hono](https://zenn.dev/morinokami/articles/hono-as-a-building-block-for-metaframeworks)** `Zenn` いいね 18 ・ 12/23
  <br>**何の話**: Astro v7 と Void で Hono がメタフレームワークの中でどう使われているかの紹介<br>Astro v7 の Advanced Routing はリクエスト処理を部品に分けるため、astro/hono で Hono のミドルウェアを組み込める。Void は routes のファイルから Hono アプリを生成し、ミドルウェアもそのまま Hono のものを使う。Hono はどちらでも必須ではなく、Astro は選択肢、Void は基盤として使うという関わり方の違いを整理している。
- **[アプリがカクカク重い原因は「すりガラス」だった！スマホをサクサク軽くした工夫](https://qiita.com/raphael-kawabata/items/1899cf9e81ca52756b19)** `Qiita` いいね 15・ストック 1 ・ 12/24
  <br>**何の話**: Flutter のすりガラス表現が Android で重い原因と、見た目を保った軽量化の工夫<br>天気アプリで並べた 10 枚のすりガラスカードが、毎フレームの BackdropFilter によるぼかし処理で重くなっていた。斜めのグラデーションと白いフチでガラス感を代用し、ぼかしを使わないようにした。カード単位で RepaintBoundary を使って描き直しを減らし、ぼかしは 1 枚だけに限定した。

## 言語・フレームワーク・DB（3 件）

- **[将棋で「双方負け」になる局面があることをLean 4で証明する](https://zenn.dev/ymg_aq/articles/dd26b9afa43de4)** `Zenn` いいね 37 ・ 12/23
  <br>**何の話**: 将棋の対局規則を Lean 4 で形式化し、双方負けになる局面を証明した記録<br>日本将棋連盟の対局規則を Lean 4 で形式化し、連続王手の千日手と不可能な着手が重なる棋譜で双方が反則負けになることを証明した。双方の連続王手を除くと勝敗が一意に定まらない場合は 5 通りだと示した。同一の着手に優先順位を 1 文加える規定案で、二人零和有限確定完全情報ゲームになることも証明している。
- **[Spannerを初めて使って分かった、普通のRDBとは違う癖をまとめてみた](https://qiita.com/k-nakatani/items/806293d454190e72ee92)** `Qiita` いいね 15・ストック 1 ・ 12/23
  <br>**何の話**: Cloud Spanner を普通の RDB と同じ感覚で使って引っかかった 4 つの癖<br>主キーを連番や時刻にすると新しい行が同じ範囲に集まり書き込みが 1 台に偏るため、UUID バージョン 4 を使う。PENDING_COMMIT_TIMESTAMP はコミット前の値を返せず、同じトランザクションでの読み取りもできなくなる。インターリーブは親子を近くに保存するが、後から元に戻すのが難しい。古い時点の読み取りは既定で 1 時間までしか遡れない。
- **[Spannerのトランザクションの中と外に何を書くべきか、自動の再実行から考える](https://qiita.com/k-nakatani/items/94abc7a6207942e75a2f)** `Qiita` いいね 15・ストック 1 ・ 12/23
  <br>**何の話**: Spanner のトランザクションが自動で再実行される場合に、期限付きロックが壊れる問題<br>Spanner のクライアントはトランザクションの関数を先頭から繰り返し実行するため、関数の外で計算した期限切れの時刻を書くと、エラーなしで同じ処理が 2 つ同時に走る。時刻や期限は関数の中で計算し、外部 API の呼び出しや外の変数の書き換えは関数に入れない。自前のリトライを足す前に、ライブラリが再実行しないエラーを決めるべきだとしている。

## データ・分析（4 件）

- **[データアナリストがAIを使って分析している所感（2026年12月バージョン）](https://zenn.dev/dmmdata/articles/6d5f2751d78780)** `Zenn` いいね 34 ・ 12/22
  <br>**何の話**: BigQuery の分析を AI に任せているアナリストの運用の実感<br>データアナリストが BigQuery の分析を AI に任せて感じた変化と困りごとを書いた記事。仮説検証の数字は以前より早く出せるようになったが、AI の出す集計や考察は論点がずれることがあり、「で、だから何？」となる文章も多いという。そのため論点と仮説は自分で立て、AI への指示には文字数の制限を入れている。
- **[AI時代のデータ基盤のつくり方 - 経営を動かすデータ基盤とAI時代のデータエンジニアの戦い方 -](https://speakerdeck.com/gappy50/kurashiru-data-ontology)** `Speaker Deck` ブックマーク 30 ・ 12/15
  <br>**何の話**: 用途と重要度で5段階に分けるデータ基盤の運用<br>データを用途と重要度で5段階のTierに分け、経営KPIや監査は全テストと永続保存、個人の試行は30日で自動削除する運用を紹介する。Tier 3以上からAI分析を解禁し、PdMなどの事業側がデータオーナーとして品質を担う。この循環を約1年回した結果、PRは約3000件に上り、運用も安定したと報告する。
- **[DevelopersIO 2026 知識の地図を描く ─ オントロジーとは何か？](https://speakerdeck.com/ishikawa_satoru/developersio-2026-chishiki-no-chizu-o-egaku-toha-nani-ka)** `Speaker Deck` ブックマーク 11 ・ 12/16
  <br>**何の話**: AIに業務用語の意味を伝えるためのオントロジーの役割<br>AIが生成したSQLはエラーなく動いたが、売上の定義（shipped の受注のみ）がテーブルに書かれていないため、関東の売上が正解より約3割多く出た。人は社内規程を知っているので意味を補えるが、AIは補えない。そのため業務の意味を機械可読なオントロジーとして描き、データの側に書いておく必要があると結論づける。
- **[データエンジニアがお家データ分析基盤を構築してみた](https://zenn.dev/kyami/books/682c24e6d59b67)** `Zenn` 12/20
  <br>**何の話**: 自宅の小型 PC でデータ基盤を一から作る連載形式の記事<br>N100 のミニ PC 2 台に Kubernetes を構築し、Argo CD、Longhorn、Sealed Secrets で運用の土台を作る流れを書いている。Zenn の記事データを Go で取得して dbt と DuckDB で加工し、Dagster で毎日回して Lightdash で見られるようにするまでを章立てている。

## チーム・働き方・キャリア（2 件）

- **[越境が大事っぽいけどむずい](https://zenn.dev/levtech/articles/0795f69b112afd)** `Zenn` いいね 64 ・ 12/22
  <br>**何の話**: 他チームを巻き込んだ管理画面刷新が進まなかった経緯と学び<br>社内の管理画面を複数チームで共用している刷新案件で、目的を広げすぎて一か月進まなかった経緯を書く。上長は管理画面のことだけを先に決め、使う人が違うサイトは独立させる方針を示したところ、一気に動いた。学びは、目的に優先順位をつけること、白紙で合意を取らず案を出すこと、決められる人と先行事例の人を早めに巻き込むことの 3 つ。
- **[今だからこそ話したい、 プロダクトに魂をこめるということ Building Products with Soul — Now More Than Ever](https://speakerdeck.com/mosa_siru/building-products-with-soul-now-more-than-ever)** `Speaker Deck` ブックマーク 34 ・ 12/18
  <br>**何の話**: AIで並列開発が速くなった組織で、プロダクトの体験を守る方法<br>AIと組織の並列化でプロダクト開発は速くなったが、直前に作り直す機能や、使われない機能、似た機能の重複といった問題が起きたと報告する。バクラクでは2年でマージされるPRが27倍になったという。対策として、判断の理由や会社の思想を社内で語る機会を増やし、体験にこだわる考えを組織に広げたと述べる。

## その他（1 件）

- **[3DGS ＆ XGRIDS - 基礎 &応用術 v2 - XR Kaigi 2026](https://www.docswell.com/s/lileaLab/K6NXY9-261201)** `Docswell` ブックマーク 7 ・ 12/1
  <br>**何の話**: 3DGSとXGRIDSによる3Dデジタルアーカイブの手法比較と活用例<br>3Dデジタルアーカイブの手法を比べ、地上型レーザースキャナは82地点で約4時間、ミラーレス一眼は6000枚で約5時間半かかるのに対し、XGRIDSは3スキャン30分で済むと示す。形状の正確さはレーザーが強く、見た目の鮮明さや色は3DGSが勝るため、用途で使い分けるべきだと結論づける。既存の3DGSデータの差分検出や文字検索といった活用例も紹介する。

## 一行だけ（16 件）

中身が一般論にとどまるもの、告知や日記、技術と関係の薄い読み物。

- [身の回りをすべてMuseに丸投げしてみた](https://www.docswell.com/s/rimulab9/5GN3J4-20261204) `Docswell` `AI を使った開発` — パーソナルAIエージェントMuseに生活の記録を任せてみた事例
- [誰も教えてくれない論文執筆・学会発表の「暗黙知」リスト](https://qiita.com/lychee1223_Lab/items/1943231ecbc4fce68268) `Qiita` `その他` — 論文執筆と学会発表で知らないと困る作法を 60 項目にまとめた一覧
- [開発以外でバリューを出す](https://qiita.com/hikarunwwwwwwwwwwwwwwww/items/45b3ebffb97b6cfc0f46) `Qiita` `チーム・働き方・キャリア` — エンジニアが開発以外で信頼を積み、仕事を任されるようになるという心構え
- [バンドマン採用でエンジニアになってみた件について](https://qiita.com/shoki_takahashi_bd/items/4af338b65b75ac79f7fe) `Qiita` `チーム・働き方・キャリア` — バンド活動からエンジニアになった新卒が、1 年目を振り返った個人の感想
- [Google Cloud の FDE について紹介](https://zenn.dev/google_cloud_jp/articles/ddee2b440b5eff) `Zenn` `チーム・働き方・キャリア` — Google Cloud Japan の Forward Deployed Engineer という職種の紹介と採用案内
- [Software Factory のその先 - プロダクト開発を支える "Open Kitchen" へ](https://speakerdeck.com/izumin5210/beyond-the-software-factory-toward-an-open-kitchen) `Speaker Deck` `AI を使った開発` — （スライドの文字を取得できず、内容を判断できなかった）
- [【AI vs サンタ】1歳の娘へのクリスマスプレゼント対決！サンタ（親）がAIに負けるわけないよね（フラグ）](https://qiita.com/Kuroyanagi96/items/010a5d7afcba97bd522e) `Qiita` `AI を使った開発` — 1 歳の娘へのクリスマスプレゼントを Claude と親のどちらが選ぶかを試した体験談
- [社会人になっても勉強のやり方を教わっている話](https://qiita.com/n0gu/items/be15bf4761d4e8e35556) `Qiita` `チーム・働き方・キャリア` — 新人が試験作業の丸覚えをやめ、作業の意味を調べる勉強に切り替えた話
- [正解がないなんて、と思っていたけど](https://qiita.com/kaz--sa/items/8d2a2725e68023c8fccf) `Qiita` `チーム・働き方・キャリア` — 入社 3 年目の筆者が、正解のない仕事との付き合い方を振り返る体験談
- [チームビルディングとしての雑談のすすめ](https://zenn.dev/gonsee/articles/28b252377563f5) `Zenn` `チーム・働き方・キャリア` — iOS チームの定例で行う雑談会の運用とアンケート結果の紹介
- [犬図鑑がバズったと思ったら勝手にミームコインにされて謎の勧誘が殺到した話](https://qiita.com/moroi/items/80ac748dc1f41cb03dbe) `Qiita` `その他` — 個人開発の犬図鑑が話題になり、勝手にミームコインを作られた経緯と注意点
- [CS業務におけるセキュアなAI環境基盤の構築にチャレンジしてみた件](https://qiita.com/kumamon3150/items/eabc705ff74be29bbde8) `Qiita` `AI を使った開発` — CS 業務向けのセキュアな AI 環境基盤の構想と、BigQuery ベクトル検索に決めた経緯
- [Kubestronautへの道のり～5つの資格で広がったKubernetesの視野](https://qiita.com/dsol_rin/items/58e7d21a5edee33bc8ee) `Qiita` `クラウド・インフラ` — Kubernetes 関連の 5 つの資格を取って Kubestronaut になった経緯と感想
- [コスト削減の1年後。あのとき始めておいて、本当によかった。](https://qiita.com/ryu_ji_0501/items/5feda583986995c44696) `Qiita` `クラウド・インフラ` — AWS のコスト削減は、月額の額より開始時期が年間の効果を大きく左右するという主張
- [株式会社リンケージを退職します（次は未定） - #あすみかんの上にあすみかん](https://asumikam.com/entry/2026/12/24/205711) `asumikam.com` `チーム・働き方・キャリア` — 株式会社リンケージを退職し、次の仕事は未定だと知らせる記事
- [Velo by Wix入門](https://zenn.dev/niibori/books/velobywix-beginner-book-0000) `Zenn` `フロントエンド` — Wix の開発基盤 Velo の有料入門書。目次だけ確認できた
