"""Tests for 239. Sliding Window Maximum."""

import time

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7]),
    (([1], 1), [1]),
    (([1, -1], 1), [1, -1]),
    (([9, 11], 2), [11]),
    (([4, -2], 2), [4]),
    (([7, 2, 4], 2), [7, 4]),
    (([1, 3, 1, 2, 0, 5], 3), [3, 3, 2, 5]),
    (([5, 1, 3], 3), [5]),
    (([5, 4, 3, 2, 1], 2), [5, 4, 3, 2]),
    (([2, 2, 2, 2], 2), [2, 2, 2]),
    (([-7, -8, 7, 5, 7, 1, 6, 0], 4), [7, 7, 7, 7, 7]),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    assert sol.Solution().maxSlidingWindow(*args) == expected


def test_large_window_runs_fast():
    n, k = 40_000, 20_000
    start = time.perf_counter()
    assert sol.Solution().maxSlidingWindow(list(range(n)), k) == list(range(k - 1, n))
    assert time.perf_counter() - start < 1.0, "recomputing each window's max is too slow"


def test_large_decreasing_input():
    n, k = 100_000, 1_000
    nums = list(range(n, 0, -1))
    assert sol.Solution().maxSlidingWindow(nums, k) == nums[: n - k + 1]
