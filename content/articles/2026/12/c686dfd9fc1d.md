---
title: "ネットワークエンジニアの皆さん、自分のPCからAIにラボ機器を触らせてみませんか？"
original_title: "ネットワークエンジニアの皆さん、自分のPCからAIにラボ機器を触らせてみませんか？"
source_url: "https://qiita.com/eiuemura/items/ddc3a353a322afc380f7"
feed_id: "qiita-trend"
date: 2026-12-06T13:16:51+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["新機能・アップデート"]
technologies: ["MCP", "Claude", "AI エージェント"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "AI を使った開発"
level: "normal"
about: "ネットワークラボ機器をAIから操作するMCPサーバーの仕組みと狙い"
digest_summary: "ラボ機器の設定に時間がかかる悩みから、AIがSSH/Telnet経由でルータやスイッチを操作するMCPサーバーを作った。実体はtmuxをPythonから制御する単純な構成で、認証情報はサーバー側に閉じ、AIにはセッション内の操作だけを渡す。LLDPでトポロジーを自動探索し、確定後に利用する。機種ごとのマニュアルや検証結果をリファレンスとして参照させる点も特徴で、実機確認は必要だと筆者は述べている。"
priority_reason: "focus話題だが具体的な手順や数値比較が少ないため"
site_name: "Qiita"
reactions: "いいね 16・ストック 2"
---

AIからラボのネットワーク機器を操作するためのMCPサーバー「Network Lab MCP」を作った経緯と仕組みの紹介記事。中身はPythonとtmuxを組み合わせ、SSH/Telnetのセッションを維持してコマンドを送受信し、結果をAIに渡す構成になっている。認証情報はMCPサーバー側で管理してAIには渡さず、LLDPで探索したトポロジーを確定してから渡す。機種ごとのマニュアルや検証結果を参照リファレンスとして読み込ませる工夫もある。

<!--more-->

## 要点

- tmuxをPythonから制御してSSH/Telnetセッションを維持し、AIに操作を渡す構成になっている
- 認証情報はAIに渡さず、トポロジーはLLDPから探索して確定する仕組みになっている
- 機種や技術ごとのリファレンスを読み込ませて、初めての機器でも操作できるようにしている

[元記事を読む](https://qiita.com/eiuemura/items/ddc3a353a322afc380f7)
