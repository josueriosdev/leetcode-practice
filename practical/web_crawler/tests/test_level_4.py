"""Level 4: failing pages, for both crawl and crawl_concurrent."""

import pytest

from common import load_practical
from crawler_helpers import FakeWeb, finishes, u, wide_site

sol = load_practical(__file__)

SITE = {
    u(): [u("ok"), u("broken"), u("slow")],
    u("ok"): [u("broken")],
    u("broken"): [u("hidden")],
    u("slow"): [u("behind_slow")],
}

both = pytest.mark.parametrize("name", ["crawl", "crawl_concurrent"])


def run(name, web, start=None):
    return finishes(getattr(sol, name), start or u(), web.get_urls)


@both
def test_page_that_always_fails_is_left_out(name):
    web = FakeWeb(SITE, fail={u("broken")})
    result = run(name, web)
    assert u("broken") not in result
    assert u("hidden") not in result
    assert web.fetch_count(u("hidden")) == 0


@both
def test_failing_page_is_tried_exactly_twice(name):
    web = FakeWeb(SITE, fail={u("broken")})
    run(name, web)
    assert web.fetch_count(u("broken")) == 2


@both
def test_page_that_fails_once_is_kept(name):
    web = FakeWeb(SITE, flaky={u("slow"): 1})
    result = run(name, web)
    assert u("slow") in result
    assert u("behind_slow") in result
    assert web.fetch_count(u("slow")) == 2


@both
def test_page_that_fails_twice_is_left_out(name):
    web = FakeWeb(SITE, flaky={u("slow"): 2})
    result = run(name, web)
    assert u("slow") not in result
    assert u("behind_slow") not in result
    assert web.fetch_count(u("slow")) == 2


@both
def test_rest_of_the_site_is_still_crawled(name):
    web = FakeWeb(SITE, fail={u("broken")}, flaky={u("slow"): 1})
    assert run(name, web) == [u(), u("behind_slow"), u("ok"), u("slow")]


@both
def test_start_page_fails(name):
    web = FakeWeb({u(): [u("a")]}, fail={u()})
    assert run(name, web) == []
    assert web.fetch_count(u()) == 2
    assert web.fetch_count(u("a")) == 0


@both
def test_healthy_pages_fetched_once(name):
    web = FakeWeb(SITE, fail={u("broken")})
    run(name, web)
    assert web.fetch_count(u()) == 1
    assert web.fetch_count(u("ok")) == 1


@both
def test_many_failures_still_finish(name):
    pages = wide_site(30)
    failing = {u(f"p{i}") for i in range(1, 30, 2)}
    web = FakeWeb(pages, delay=0.005, fail=failing)
    result = run(name, web)
    assert len(result) == 30 - len(failing)
    assert all(web.fetch_count(x) == 2 for x in failing)


@both
def test_handles_other_exception_types(name):
    class Boom(Exception):
        pass

    def get_urls(url):
        if url == u("bad"):
            raise Boom()
        return [u("bad"), u("good")] if url == u() else []

    assert finishes(getattr(sol, name), u(), get_urls) == [u(), u("good")]
