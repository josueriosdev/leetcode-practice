"""Level 2: fragments, query strings, max_pages."""

from common import load_practical
from crawler_helpers import FakeWeb, u

sol = load_practical(__file__)

SITE = {
    u(): [u("a#intro"), u("b")],
    u("a"): [u("a#more"), u("c")],
    u("b"): [u("d")],
}


def test_example_from_the_level():
    web = FakeWeb(SITE)
    assert sol.crawl(u(), web.get_urls) == [u(), u("a"), u("b"), u("c"), u("d")]


def test_fragments_are_dropped_before_fetching():
    web = FakeWeb(SITE)
    sol.crawl(u(), web.get_urls)
    assert web.fetch_count(u("a")) == 1
    assert web.fetch_count(u("a#intro")) == 0
    assert web.fetch_count(u("a#more")) == 0


def test_fragment_on_a_link_back_to_the_start():
    web = FakeWeb({u(): [u("#top"), u("x")], u("x"): [u("#bottom")]})
    assert sol.crawl(u(), web.get_urls) == [u(), u("x")]
    assert web.total_fetches() == 2


def test_query_strings_are_different_pages():
    web = FakeWeb({u(): [u("a?p=2"), u("a"), u("a?p=2#x")]})
    assert sol.crawl(u(), web.get_urls) == [u(), u("a"), u("a?p=2")]
    assert web.total_fetches() == 3


def test_max_pages_takes_the_nearest_pages():
    web = FakeWeb({
        u(): [u("a"), u("b"), u("c")],
        u("a"): [u("a1"), u("a2")],
        u("b"): [u("b1")],
        u("c"): [],
    })
    assert sol.crawl(u(), web.get_urls, max_pages=4) == [u(), u("a"), u("b"), u("c")]
    assert web.total_fetches() == 4


def test_max_pages_result_was_all_fetched():
    web = FakeWeb(SITE)
    result = sol.crawl(u(), web.get_urls, max_pages=3)
    assert result == [u(), u("a"), u("b")]
    assert all(web.fetch_count(x) == 1 for x in result)
    assert web.total_fetches() == 3


def test_max_pages_one():
    web = FakeWeb(SITE)
    assert sol.crawl(u(), web.get_urls, max_pages=1) == [u()]
    assert web.total_fetches() == 1


def test_max_pages_bigger_than_the_site():
    web = FakeWeb(SITE)
    assert sol.crawl(u(), web.get_urls, max_pages=100) == [u(), u("a"), u("b"), u("c"), u("d")]


def test_max_pages_none_means_no_limit():
    web = FakeWeb(SITE)
    assert len(sol.crawl(u(), web.get_urls, max_pages=None)) == 5


def test_fragment_on_the_start_url():
    web = FakeWeb({u(): [u("a")]})
    assert sol.crawl(u("#top"), web.get_urls) == [u(), u("a")]
    assert web.fetch_count(u("#top")) == 0
