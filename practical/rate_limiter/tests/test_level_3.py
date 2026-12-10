"""Level 3: RateLimiter with rules per endpoint and retry_after."""

from common import load_practical

sol = load_practical(__file__)


def limiter():
    return sol.RateLimiter({"/charge": (2, 10)}, default=(1, 5))


def test_example_from_the_level_file():
    lim = limiter()
    assert lim.check(1, "a", "/charge") == (True, 0)
    assert lim.check(3, "a", "/charge") == (True, 0)
    assert lim.check(4, "a", "/charge") == (False, 7)
    assert lim.check(4, "a", "/list") == (True, 0)
    assert lim.check(6, "a", "/list") == (False, 3)
    assert lim.check(6, "a", "/other") == (True, 0)
    assert lim.check(11, "a", "/charge") == (True, 0)


def test_retry_after_is_exactly_enough():
    lim = limiter()
    lim.check(1, "a", "/charge")
    lim.check(3, "a", "/charge")
    allowed, wait = lim.check(5, "a", "/charge")
    assert (allowed, wait) == (False, 6)
    assert lim.check(5 + wait - 1, "a", "/charge")[0] is False
    assert lim.check(5 + wait, "a", "/charge") == (True, 0)


def test_retry_after_uses_the_oldest_counted_request():
    lim = sol.RateLimiter({}, default=(3, 10))
    for t in (0, 4, 6):
        lim.check(t, "a", "/x")
    assert lim.check(7, "a", "/x") == (False, 3)
    assert lim.check(10, "a", "/x") == (True, 0)
    assert lim.check(11, "a", "/x") == (False, 3)    # now 4, 6 and 10 count


def test_clients_and_endpoints_are_separate():
    lim = limiter()
    lim.check(1, "a", "/charge")
    lim.check(1, "a", "/charge")
    assert lim.check(2, "a", "/charge")[0] is False
    assert lim.check(2, "b", "/charge") == (True, 0)
    assert lim.check(2, "a", "/refund") == (True, 0)


def test_default_endpoints_do_not_share_a_count():
    lim = limiter()
    assert lim.check(1, "a", "/x") == (True, 0)
    assert lim.check(1, "a", "/y") == (True, 0)
    assert lim.check(1, "a", "/x")[0] is False


def test_rejections_do_not_push_retry_later():
    lim = sol.RateLimiter({}, default=(1, 10))
    lim.check(0, "a", "/x")
    assert lim.check(3, "a", "/x") == (False, 7)
    assert lim.check(8, "a", "/x") == (False, 2)
    assert lim.check(10, "a", "/x") == (True, 0)


def test_same_timestamp():
    lim = sol.RateLimiter({"/x": (2, 5)}, default=(1, 1))
    assert [lim.check(3, "a", "/x") for _ in range(3)] == [(True, 0), (True, 0), (False, 5)]


def test_earlier_classes_still_work():
    assert [sol.FixedWindowLimiter(1, 10).allow(t, "a") for t in (0,)] == [True]
    slide = sol.SlidingWindowLimiter(1, 10)
    assert [slide.allow(t, "a") for t in (0, 9, 10)] == [True, False, True]
