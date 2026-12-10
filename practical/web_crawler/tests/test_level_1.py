"""Level 1: crawl every page on the start page's host."""

from common import load_practical
from crawler_helpers import FakeWeb, u

sol = load_practical(__file__)


def test_single_page():
    web = FakeWeb({u(): []})
    assert sol.crawl(u(), web.get_urls) == [u()]
    assert web.fetch_count(u()) == 1


def test_example_from_the_level():
    web = FakeWeb({
        u(): [u("a"), "https://other.com/"],
        u("a"): [u(), u("b")],
    })
    assert sol.crawl(u(), web.get_urls) == [u(), u("a"), u("b")]
    assert web.fetch_count("https://other.com/") == 0


def test_result_is_sorted():
    web = FakeWeb({u(): [u("z"), u("m"), u("a")]})
    assert sol.crawl(u(), web.get_urls) == [u(), u("a"), u("m"), u("z")]


def test_cycles_fetch_each_page_once():
    web = FakeWeb({
        u(): [u("a"), u()],
        u("a"): [u("b"), u()],
        u("b"): [u("a"), u(), u("b")],
    })
    assert sol.crawl(u(), web.get_urls) == [u(), u("a"), u("b")]
    assert web.fetched() == [u(), u("a"), u("b")]
    assert web.total_fetches() == 3


def test_link_listed_many_times():
    web = FakeWeb({u(): [u("a")] * 5, u("a"): [u("a")] * 5})
    assert sol.crawl(u(), web.get_urls) == [u(), u("a")]
    assert web.fetch_count(u("a")) == 1


def test_other_hosts_are_not_fetched_or_returned():
    web = FakeWeb({
        u(): ["https://other.com/x", "https://blog.ex.com/", u("a")],
        "https://other.com/x": [u("secret")],
        u("a"): ["https://ex.org/"],
    })
    assert sol.crawl(u(), web.get_urls) == [u(), u("a")]
    assert web.fetched() == [u(), u("a")]


def test_dead_end_page_is_included():
    web = FakeWeb({u(): [u("missing")]})
    assert sol.crawl(u(), web.get_urls) == [u(), u("missing")]
    assert web.fetch_count(u("missing")) == 1


def test_start_somewhere_other_than_the_root():
    web = FakeWeb({u("a"): [u("b")], u("b"): [u()], u(): [u("c")]})
    assert sol.crawl(u("a"), web.get_urls) == [u(), u("a"), u("b"), u("c")]


def test_very_deep_site():
    n = 3000
    pages = {u(f"p{i}"): [u(f"p{i + 1}")] for i in range(n)}
    web = FakeWeb(pages)
    result = sol.crawl(u("p0"), web.get_urls)
    assert len(result) == n + 1
    assert web.total_fetches() == n + 1


def test_host_is_compared_by_hostname():
    web = FakeWeb({u(): ["http://ex.com/a", "https://EX.com/b", "https://ex.com:8443/c"]})
    assert sol.crawl(u(), web.get_urls) == ["http://ex.com/a", "https://EX.com/b", u(), "https://ex.com:8443/c"]
