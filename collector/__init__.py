"""RSS/Atom を集めて日本語要約・分類し、Hugo 用の Markdown を書き出す collector。"""

from datetime import timedelta, timezone

JST = timezone(timedelta(hours=9), name="JST")
