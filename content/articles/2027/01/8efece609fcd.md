---
title: "TypeScriptの環境にJest + React Testing Libraryをインストールする"
original_title: "【テスト】TypeScriptの環境にJest + React Testing Libraryをインストールする"
source_url: "https://qiita.com/ryu0947/items/83ea22a34b6a456d823e"
feed_id: "qiita-trend"
date: 2027-01-01T17:22:38+09:00
collected_at: 2027-01-02T10:49:15+09:00
categories: ["解説・考察"]
technologies: ["TypeScript", "Visual Studio"]
sources: ["Qiita"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "言語・フレームワーク・DB"
level: "brief"
about: "TypeScript環境にJestとReact Testing Libraryを導入する設定手順"
digest_summary: ""
priority_reason: "一般的な環境構築手順で目新しさが少ない"
site_name: "Qiita"
reactions: "いいね 2・ストック 0"
---

TypeScriptとReact・Viteで作った環境に、テストツールのJestとReact Testing Libraryを導入する手順をまとめた記事。ts-jestでTypeScriptをトランスパイルし、jsdomでブラウザ環境を再現する設定や、jest.config.jsの各項目の意味を説明している。jest-domをセットアップファイルで読み込む方法や、tsconfig.jsonの変更、テストスクリプトの追加、App.tsxの表示を確認する簡単なテストまで順に書いている。公式ドキュメントが英語中心で苦労したという筆者の感想も添えられている。

<!--more-->

## 要点

- ts-jestのpresetを指定し、jest.config.jsでjsdomとCSS用のモック設定を行う
- jest-domをjest.setup.tsで読み込み、各テストファイルでの重複インポートを避ける
- React Testing LibraryとuserEventを入れ、h1の表示を確認する簡単なテストで動作を確かめる

[元記事を読む](https://qiita.com/ryu0947/items/83ea22a34b6a456d823e)
