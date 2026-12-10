"""Level 1: FixedWindowLimiter."""

from common import load_practical

sol = load_practical(__file__)


def limiter(limit=2, window=10):
    return sol.FixedWindowLimiter(limit, window)


def test_allows_up_to_the_limit():
    lim = limiter()
    assert [lim.allow(t, "a") for t in (1, 3, 5)] == [True, True, False]


def test_new_window_starts_fresh():
    lim = limiter()
    for t in (1, 3, 5, 9):
        lim.allow(t, "a")
    assert lim.allow(10, "a") is True
    assert lim.allow(19, "a") is True
    assert lim.allow(19, "a") is False


def test_window_edges():
    lim = limiter(limit=1, window=10)
    assert lim.allow(9, "a") is True
    assert lim.allow(10, "a") is True     # 10 is the start of the next window
    assert lim.allow(19, "a") is False
    assert lim.allow(20, "a") is True


def test_clients_are_independent():
    lim = limiter()
    lim.allow(1, "a")
    lim.allow(2, "a")
    assert lim.allow(3, "a") is False
    assert lim.allow(3, "b") is True
    assert lim.allow(4, "b") is True
    assert lim.allow(5, "b") is False


def test_same_timestamp_many_requests():
    lim = limiter(limit=3, window=5)
    assert [lim.allow(7, "a") for _ in range(5)] == [True, True, True, False, False]


def test_skipping_many_windows():
    lim = limiter(limit=1, window=10)
    assert lim.allow(0, "a") is True
    assert lim.allow(1_000_005, "a") is True
    assert lim.allow(1_000_009, "a") is False


def test_window_of_one():
    lim = limiter(limit=1, window=1)
    assert [lim.allow(t, "a") for t in (0, 0, 1, 2, 2)] == [True, False, True, True, False]


def test_rejections_do_not_change_the_next_window():
    lim = limiter(limit=2, window=10)
    for t in range(10):
        lim.allow(t, "a")
    assert [lim.allow(t, "a") for t in (10, 11, 12)] == [True, True, False]
