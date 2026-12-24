"""URL の正規化と記事 ID の生成。"""

import hashlib
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

# 追跡用のクエリパラメータ。utm_ で始まるものはすべて除く。
_TRACKING_PARAMS = {
    "fbclid",
    "gclid",
    "dclid",
    "msclkid",
    "mc_cid",
    "mc_eid",
    "_hsenc",
    "_hsmi",
    "mkt_tok",
    "ocid",
}


def _is_tracking(key: str) -> bool:
    k = key.lower()
    return k.startswith("utm_") or k in _TRACKING_PARAMS


def normalize_url(url: str) -> str:
    """重複判定用に URL を正規化する。

    - スキームとホスト名を小文字にする
    - 追跡用クエリ（utm_* など）を除き、残りをキー順に並べる
    - フラグメントと末尾スラッシュを除く
    """
    parts = urlsplit(url.strip())
    scheme = parts.scheme.lower()
    netloc = parts.netloc.lower()
    path = parts.path.rstrip("/")
    query_pairs = [
        (k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True) if not _is_tracking(k)
    ]
    query = urlencode(sorted(query_pairs))
    return urlunsplit((scheme, netloc, path, query, ""))


def article_id(url: str) -> str:
    """正規化 URL の SHA-256 の先頭 12 桁。"""
    return hashlib.sha256(normalize_url(url).encode("utf-8")).hexdigest()[:12]


def strip_tracking(url: str) -> str:
    """追跡用クエリだけを除く。保存する元記事 URL をきれいにするために使う。"""
    parts = urlsplit(url.strip())
    pairs = parse_qsl(parts.query, keep_blank_values=True)
    kept = [(k, v) for k, v in pairs if not _is_tracking(k)]
    if len(kept) == len(pairs):
        return url.strip()
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(kept), parts.fragment))


def host_of(url: str) -> str:
    return urlsplit(url).netloc.lower()
