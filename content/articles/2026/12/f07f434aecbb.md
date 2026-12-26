---
title: "GPM主衛星が観測した降水を3Dで可視化してみる"
original_title: "GPM主衛星が観測した降水を3Dで可視化してみる"
source_url: "https://qiita.com/satoshi7190/items/f2630fa8c3304f63e0b5"
feed_id: "qiita-trend"
date: 2026-12-25T07:56:40+09:00
collected_at: 2026-12-26T09:53:09+09:00
categories: ["解説・考察"]
technologies: ["Azure"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "データ・分析"
level: "normal"
about: "GPM主衛星の降水レーダ観測データを3D表示したアプリの作り方"
digest_summary: "台風11号ヒンナムノーを観測したDPRのLEVEL2データを使い、降水の高さ方向の分布をブラウザ上で立体表示した。約790MBのHDF5を必要な範囲だけ格子にまとめてZarrに変換し、数MBに縮めて静的に配信できるようにした。描画はMapLibreのCustomLayerでthree.jsを使い、レイマーチングで降水を積み重ねて表示している。衛星データを大きすぎて扱えないと考えず、格子化で手軽に可視化できることを示している。"
priority_reason: "具体的な手法と数字はあるが関心の高い話題外"
site_name: "Qiita"
reactions: "いいね 9・ストック 0"
---

GPM主衛星の二周波降水レーダ（DPR）のLEVEL2データを使い、2022年台風11号ヒンナムノーの降水を高さ方向も含めてブラウザ上の地球に3D表示した事例。G-Portalから約790MBのHDF5を取得し、必要な範囲を格子にまとめてZarrに変換することで数MBに縮小し、静的ホスティングだけで動かせるようにした。描画はMapLibreのCustomLayerでthree.jsを使い、レイマーチングによるボリュームレンダリングで降水を重ねて描いている。断面表示やカメラ操作にも対応している。

<!--more-->

## 要点

- DPRは高さ方向の降水分布を観測でき、データは軌道に沿った約245km幅の帯になる
- 約790MBのファイルを必要範囲の格子にしてZarrに分けると数MBになり、静的ホスティングで表示できる
- MapLibreのCustomLayerでthree.jsを描画し、レイマーチングで降水を重ねて表示する

[元記事を読む](https://qiita.com/satoshi7190/items/f2630fa8c3304f63e0b5)
