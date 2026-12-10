"""Level 3: crawl_concurrent."""

import time

import pytest

from common import load_practical
from crawler_helpers import FakeWeb, dense_site, finishes, tree_site, u, wide_site

sol = load_practical(__file__)


@pytest.mark.parametrize("pages", [
    {u(): [u("a"), "https://other.com/"], u("a"): [u(), u("b")]},
    {u(): [u("a#x"), u("a?q=1")], u("a"): [u("b#y")], u("b"): [u()]},
    tree_site(3, 3),
    dense_site(10),
], ids=["hosts", "fragments", "tree", "dense"])
def test_same_result_as_crawl(pages):
    expected = sol.crawl(u(), FakeWeb(pages).get_urls)
    assert finishes(sol.crawl_concurrent, u(), FakeWeb(pages, delay=0.005).get_urls) == expected


def test_each_page_fetched_exactly_once_under_contention():
    web = FakeWeb(dense_site(30), delay=0.01)
    result = finishes(sol.crawl_concurrent, u(), web.get_urls, workers=8)
    assert len(result) == 30
    assert web.total_fetches() == 30
    assert all(web.fetch_count(x) == 1 for x in result)


def test_fast_with_eight_workers():
    web = FakeWeb(wide_site(40), delay=0.05)
    start = time.perf_counter()
    result = finishes(sol.crawl_concurrent, u(), web.get_urls, workers=8)
    elapsed = time.perf_counter() - start
    assert len(result) == 40
    assert elapsed < 1.0, f"took {elapsed:.2f}s"


def test_never_more_than_workers_at_once():
    web = FakeWeb(wide_site(30), delay=0.02)
    finishes(sol.crawl_concurrent, u(), web.get_urls, workers=4)
    assert 2 <= web.max_in_flight() <= 4


def test_one_worker():
    web = FakeWeb(tree_site(2, 3), delay=0.001)
    result = finishes(sol.crawl_concurrent, u(), web.get_urls, workers=1)
    assert result == sol.crawl(u(), FakeWeb(tree_site(2, 3)).get_urls)
    assert web.max_in_flight() == 1


def test_finishes_on_a_single_page():
    web = FakeWeb({u(): []})
    assert finishes(sol.crawl_concurrent, u(), web.get_urls) == [u()]


def test_finishes_on_an_unknown_start_page():
    web = FakeWeb({})
    assert finishes(sol.crawl_concurrent, u(), web.get_urls) == [u()]


def test_long_chain_finishes():
    pages = {u(f"p{i}"): [u(f"p{i + 1}")] for i in range(200)}
    web = FakeWeb(pages)
    result = finishes(sol.crawl_concurrent, u("p0"), web.get_urls)
    assert len(result) == 201


def test_crawl_still_works():
    web = FakeWeb({u(): [u("a")]})
    assert sol.crawl(u(), web.get_urls) == [u(), u("a")]
