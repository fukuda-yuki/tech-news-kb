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
about: "AIからラボのネットワーク機器を操作するMCPサーバーの仕組みと機能"
digest_summary: "ラボ機器の設定に時間を取られがちな問題を解決するため、AIがSSH/Telnetで機器を直接操作できるMCPサーバーを作った。実装はPythonとtmuxの組み合わせで、認証情報はサーバー側に閉じ込め、LLDPによるトポロジー自動生成や並列操作にも対応する。マニュアルや検証結果をリファレンス化して参照させることで、人が毎回調べ直す手間を減らすことを狙っている。"
priority_reason: "focus外で具体的な手順や数字の検証は薄い"
site_name: "Qiita"
reactions: "いいね 16・ストック 2"
---

ラボのネットワーク機器をAIから操作するMCPサーバー「Network Lab MCP」の紹介記事。技術の根幹はPythonとtmuxで、SSH/Telnetセッションを維持し、コマンドの送受信結果をAIに渡す仕組みになっている。認証情報はMCPサーバー側で管理しAIには渡さず、LLDPでトポロジーを自動探索して確定させる。さらにマニュアルや実機検証をまとめたリファレンスをAIが参照できるようにし、初めての機器でも操作できる環境を目指している。

<!--more-->

## 要点

- AI側には認証情報を渡さず、MCPサーバー側でtmuxセッションを確立して操作だけを渡す
- LLDPでトポロジーを自動探索し、内容確認後にcommitする仕組みになっている
- 機種ごとのリファレンスをAIが読み込むことで、初見の機器でも設定や検証を進められる

[元記事を読む](https://qiita.com/eiuemura/items/ddc3a353a322afc380f7)
