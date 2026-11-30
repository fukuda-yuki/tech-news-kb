from collector.urls import article_id, normalize_url


def test_removes_tracking_params_fragment_and_trailing_slash():
    url = "HTTPS://Example.COM/posts/a/?utm_source=rss&utm_medium=feed&id=3#comments"
    assert normalize_url(url) == "https://example.com/posts/a?id=3"


def test_keeps_and_sorts_meaningful_query():
    assert normalize_url("https://e.com/p?b=2&a=1&fbclid=x") == "https://e.com/p?a=1&b=2"


def test_root_trailing_slash():
    assert normalize_url("https://e.com/") == "https://e.com"


def test_article_id_is_12_hex_and_stable_across_variants():
    a = article_id("https://e.com/post/?utm_campaign=x")
    b = article_id("https://e.com/post#top")
    assert a == b
    assert len(a) == 12
    int(a, 16)


def test_article_id_differs_for_different_urls():
    assert article_id("https://e.com/a") != article_id("https://e.com/b")
