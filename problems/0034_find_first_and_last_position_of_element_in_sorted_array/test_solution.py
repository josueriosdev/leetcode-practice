"""Tests for 34. Find First and Last Position of Element in Sorted Array."""

import time

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (([5, 7, 7, 8, 8, 10], 8), [3, 4]),
    (([5, 7, 7, 8, 8, 10], 6), [-1, -1]),
    (([], 0), [-1, -1]),
    (([1], 1), [0, 0]),
    (([1], 2), [-1, -1]),
    (([2, 2], 2), [0, 1]),
    (([1, 2, 3], 2), [1, 1]),
    (([1, 1, 1, 1, 1], 1), [0, 4]),
    (([1, 2, 2, 2, 3], 2), [1, 3]),
    (([1, 3], 2), [-1, -1]),
    (([1, 3], 0), [-1, -1]),
    (([1, 3], 4), [-1, -1]),
    (([-3, -3, -1, 0, 0, 0, 5], 0), [3, 5]),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    assert sol.Solution().searchRange(*args) == expected


def test_large_run_of_one_value():
    nums = [1] * 10 + [7] * 100_000 + [9] * 10
    assert sol.Solution().searchRange(nums, 7) == [10, 100_009]


def test_each_search_is_logarithmic():
    nums = [1] * 10 + [7] * 100_000 + [9] * 10
    start = time.perf_counter()
    for _ in range(200):
        assert sol.Solution().searchRange(nums, 7) == [10, 100_009]
    assert time.perf_counter() - start < 0.5, "each call should take O(log n), not a scan"

