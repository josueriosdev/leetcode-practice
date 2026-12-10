"""Tests for 215. Kth Largest Element in an Array."""

import random
import signal
import time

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
    (([3, 2, 1, 5, 6, 4], 2), 5),
    (([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4),
    (([1], 1), 1),
    (([2, 1], 2), 1),
    (([2, 2, 2], 2), 2),
    (([-1, -1, -3], 3), -3),
    (([7, 6, 5, 4, 3, 2, 1], 1), 7),
    (([7, 6, 5, 4, 3, 2, 1], 7), 1),
    (([5, 5, 4, 4, 3], 3), 4),
    (([-10000, 10000, 0], 2), 0),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    nums, k = args
    assert sol.Solution().findKthLargest(list(nums), k) == expected


def test_large_random_input():
    rng = random.Random(1)
    nums = [rng.randint(-10_000, 10_000) for _ in range(100_000)]
    assert sol.Solution().findKthLargest(list(nums), 50_000) == sorted(nums)[-50_000]


def test_many_equal_values_stay_fast():
    nums = [3] * 50_000 + [4] * 50_000
    start = time.perf_counter()
    assert sol.Solution().findKthLargest(nums, 60_000) == 3
    assert time.perf_counter() - start < 2, "equal values should not make this quadratic"
