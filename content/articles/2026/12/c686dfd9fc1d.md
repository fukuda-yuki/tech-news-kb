---
title: "ネットワークエンジニアの皆さん、自分のPCからAIにラボ機器を触らせてみませんか？"
original_title: "ネットワークエンジニアの皆さん、自分のPCからAIにラボ機器を触らせてみませんか？"
source_url: "https://qiita.com/eiuemura/items/ddc3a353a322afc380f7"
feed_id: "qiita-trend"
date: 2026-12-06T13:16:51+09:00
collected_at: 2026-12-25T00:26:48+09:00
categories: ["新機能・アップデート"]
technologies: ["MCP", "Claude"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "AI を使った開発"
level: "normal"
about: "AIからラボのネットワーク機器を操作するMCPサーバーの紹介"
digest_summary: "ラボ機器の設定に時間がかかる問題を解決するため、AIにラボ機器を直接操作させるMCPサーバー「Network Lab MCP」を開発したと説明している。技術的にはPythonとtmuxでSSH/Telnetセッションを制御し、認証情報はAIに渡さない設計にしている。LLDPによるトポロジー自動探索や、マニュアルを使ったリファレンス参照も備えている。具体的な検証数値や比較は示されていないが、機能と設計の全体像は把握できる。"
priority_reason: "AI連携の新ツールで設計の概要は具体的"
site_name: "Qiita"
reactions: "いいね 16・ストック 2"
---

ラボのネットワーク機器をAIから操作するMCPサーバー「Network Lab MCP」を作った経緯と仕組みを紹介している。実体はPythonとtmuxでSSH/Telnetセッションを維持し、結果をAIに渡す構成である。認証情報はMCPサーバー側で管理しAIには渡さず、ネットワークトポロジーはLLDPから探索して確定させる仕組みになっている。機種ごとのマニュアルや検証結果をリファレンスとしてAIに読ませ、初めての機器も操作できるようにすることを目指している。

<!--more-->

## 要点

- 認証情報はMCPサーバー側で保持し、AIには確立済みセッション内の操作だけを渡す
- トポロジーはLLDPから自動探索し、内容を確認してからcommitする仕組み
- マニュアルや実機検証の結果をAIが参照できるリファレンスとして整理している

[元記事を読む](https://qiita.com/eiuemura/items/ddc3a353a322afc380f7)
