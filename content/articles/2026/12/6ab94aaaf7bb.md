---
title: "ping はもう setuid されていないし、raw socket も使ってない"
original_title: "ping はもう setuid されていないし、raw socket も使ってない"
source_url: "https://zenn.dev/kariya_mitsuru/articles/7c3e9a51d0b264"
feed_id: "zenn-trend"
date: 2026-12-27T16:43:48+09:00
collected_at: 2026-12-28T09:33:54+09:00
categories: ["解説・考察"]
technologies: ["Claude"]
sources: ["Zenn"]
model: "claude-haiku-5-5"
digest: "articles"
topic: "その他"
level: "normal"
about: "Linux の ping が特権なしで動く仕組みと Capability の付け方を検証した記事"
digest_summary: "AlmaLinux の ping は setuid も Capability もないが、SOCK_DGRAM の ping ソケットを使うため一般ユーザーでも動作する。ping_group_range は既定で誰も使えない値だが、systemd が全グループに広げている。Ubuntu の ping は cap_net_raw を付けているものの ping ソケットが使える限り使われず、ネームスペースで ping ソケットを無効化すると raw socket に切り替わって初めて必要になる。e フラグは不要で p だけで十分であり、ep だと制限環境で起動すらできなくなるため、Ubuntu のパッケージ側の付け方は見直すべきだとしている。"
priority_reason: "Linux 特権の仕組みを検証しており、具体的な手順と結論がある"
site_name: "Zenn"
reactions: "いいね 57"
---

AlmaLinux の ping には setuid も Capability も付いていないのに一般ユーザーで動く理由を、strace やネームスペースを使って検証している。ping は SOCK_DGRAM の ping ソケットを優先して使い、ICMP Echo だけを扱うためraw socket と特権が不要になっている。Ubuntu の ping に付いた cap_net_raw は ping ソケットが使えない環境での保険であり、その付け方の e フラグは不要で p だけで十分だと結論づけている。

<!--more-->

## 要点

- ping ソケットは SOCK_DGRAM と IPPROTO_ICMP で作られ、ICMP Echo だけを扱うため特権が不要になっている
- ping_group_range の範囲が広がっていれば一般ユーザーでも ping ソケットを使え、raw socket の Capability は保険にすぎない
- Ubuntu の cap_net_raw は =ep より =p で付けるべきで、e があると CAP_NET_RAW が得られない環境で起動できなくなる

[元記事を読む](https://zenn.dev/kariya_mitsuru/articles/7c3e9a51d0b264)
