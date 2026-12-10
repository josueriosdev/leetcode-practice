"""Level 2: SlidingWindowLimiter."""

import time

from common import load_practical

sol = load_practical(__file__)


def limiter(limit=2, window=10):
    return sol.SlidingWindowLimiter(limit, window)


def test_example_from_the_level_file():
    lim = limiter()
    assert [lim.allow(t, "a") for t in (8, 9, 10, 17, 18, 19)] == [True, True, False, False, True, True]


def test_request_stops_counting_exactly_window_later():
    lim = limiter(limit=1, window=10)
    assert lim.allow(0, "a") is True
    assert lim.allow(9, "a") is False
    assert lim.allow(10, "a") is True


def test_rejected_requests_do_not_count():
    lim = limiter(limit=2, window=10)
    assert [lim.allow(t, "a") for t in (0, 1, 5, 9)] == [True, True, False, False]
    assert lim.allow(10, "a") is True     # only 0 has dropped out, 5 and 9 never counted
    assert lim.allow(11, "a") is True


def test_clients_are_independent():
    lim = limiter(limit=1, window=10)
    assert lim.allow(0, "a") is True
    assert lim.allow(1, "b") is True
    assert lim.allow(2, "a") is False
    assert lim.allow(3, "b") is False


def test_same_timestamp_many_requests():
    lim = limiter(limit=3, window=5)
    assert [lim.allow(4, "a") for _ in range(4)] == [True, True, True, False]
    assert [lim.allow(9, "a") for _ in range(4)] == [True, True, True, False]


def test_long_gap_resets():
    lim = limiter(limit=2, window=10)
    lim.allow(1, "a")
    lim.allow(2, "a")
    assert [lim.allow(500, "a"), lim.allow(500, "a"), lim.allow(500, "a")] == [True, True, False]


def test_fixed_limiter_still_works():
    lim = sol.FixedWindowLimiter(2, 10)
    assert [lim.allow(t, "a") for t in (8, 9, 10, 11, 12)] == [True, True, True, True, False]


def test_many_requests_run_fast():
    lim = limiter(limit=5, window=100)
    start = time.perf_counter()
    allowed = sum(lim.allow(t, "a") for t in range(100_000))
    assert allowed == 5_000
    assert time.perf_counter() - start < 2, "old requests should stop costing time"
