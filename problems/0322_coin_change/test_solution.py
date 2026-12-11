"""Tests for 322. Coin Change."""

import signal

import pytest

from common import load_solution

sol = load_solution(__file__)


@pytest.fixture(autouse=True)
def time_limit():
    """Fail a test that runs past 10 seconds instead of hanging."""
    def stop(*_):
        pytest.fail("ran for more than 10 seconds; is the solution exponential or quadratic?")

    signal.signal(signal.SIGALRM, stop)
    signal.alarm(10)
    yield
    signal.alarm(0)


CASES = [
    (([1, 2, 5], 11), 3),
    (([2], 3), -1),
    (([1], 0), 0),
    (([1], 1), 1),
    (([1, 3, 4], 6), 2),
    (([2, 5, 10, 1], 27), 4),
    (([3, 7], 5), -1),
    (([5, 3], 7), -1),
    (([2147483647], 2), -1),
    (([186, 419, 83, 408], 6249), 20),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    coins, amount = args
    assert sol.Solution().coinChange(list(coins), amount) == expected


def test_largest_amount():
    assert sol.Solution().coinChange([1, 2, 5], 10_000) == 2_000
    assert sol.Solution().coinChange([7, 13, 29, 31], 9_999) == 323


def test_many_coins():
    assert sol.Solution().coinChange(list(range(411, 423)), 9_864) == 24
