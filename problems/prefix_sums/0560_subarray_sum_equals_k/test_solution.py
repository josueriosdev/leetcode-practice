"""Tests for 560. Subarray Sum Equals K."""

import time

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (([1, 1, 1], 2), 2),
    (([1, 2, 3], 3), 2),
    (([1], 0), 0),
    (([1], 1), 1),
    (([0, 0, 0], 0), 6),
    (([1, -1, 0], 0), 3),                       # negatives break a sliding window
    (([-1, -1, 1], 0), 1),
    (([3, 4, 7, 2, -3, 1, 4, 2], 7), 4),
    (([1, 2, 1, 2, 1], 3), 4),
    (([-1, -1, -1], -2), 2),
    (([1000, -1000, 1000, -1000], 0), 4),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    nums, k = args
    assert sol.Solution().subarraySum(list(nums), k) == expected


def test_large_input_runs_fast():
    n = 20_000
    start = time.perf_counter()
    assert sol.Solution().subarraySum([0] * n, 0) == n * (n + 1) // 2
    assert time.perf_counter() - start < 1
