---
title: "Datadog の Rust 向け SDK は OpenTelemetry をどう使っているのか、実装を追ってみた"
original_title: "Datadog の Rust 向け SDK は OpenTelemetry をどう使っているのか、実装を追ってみた"
source_url: "https://zenn.dev/kentishi/articles/66c22357266144"
feed_id: "zenn-trend"
date: 2026-12-29T20:16:02+09:00
collected_at: 2026-12-30T10:46:04+09:00
categories: ["解説・考察"]
technologies: ["Azure", "GitHub（全般）"]
sources: ["Zenn"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "テスト・品質"
level: "normal"
about: "Rust 製注文 API の OpenTelemetry 計装を dd-trace-rs に載せ替えた検証と実装追跡"
digest_summary: "既存の OpenTelemetry 計装は Axum 側もOTel Collector 向け送信処理もそのまま使い回せた。dd-trace-rs は内部で OTel Rust SDK の Builder に Datadog の Sampler と SpanProcessor を登録しており、Span 作成は OTel SDK が担う。1 つの TracerProvider に BatchSpanProcessor を追加することで、同一 Span を Datadog Agent と OTel Collector の両方に送信できた。リトライ時にサンプリング判断を Keep に変えてヘッダーで伝える点も示している。"
priority_reason: "OTel 計装の移行実装が具体的に検証されている"
site_name: "Zenn"
reactions: "いいね 1"
---

Rust で OpenTelemetry により計装した注文 API を、Datadog の公式 Rust SDK である dd-trace-rs に載せ替えて検証した記事。Span の作成は内部で OpenTelemetry Rust SDK が行っており、既存の Axum 計装や OTel Collector 向けの BatchSpanProcessor をそのまま使い回せた。1 つの TracerProvider に 2 つの SpanProcessor を登録すると、同じ Span を Datadog Agent と OTel Collector の両方に送れる。Span の送信タイミングや、リトライ時のサンプリング判断の扱いも実装から追っている。

<!--more-->

## 要点

- dd-trace-rs は内部で OpenTelemetry Rust SDK の Builder に Datadog の Sampler と SpanProcessor を登録しており、Span 生成も OTel SDK が担う
- with_span_processor で BatchSpanProcessor を追加すれば、同じ Span を Datadog Agent と OTel Collector の両方に送れる
- DatadogSpanProcessor は Trace ID ごとに Span を管理し、同一プロセス内で全 Span が終了してからまとめて送るため、送信タイミングが BatchSpanProcessor と異なる

[元記事を読む](https://zenn.dev/kentishi/articles/66c22357266144)
