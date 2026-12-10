"""Tests for 1438. Longest Continuous Subarray With Absolute Diff <= Limit."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (([8, 2, 4, 7], 4), 2),
    (([10, 1, 2, 4, 7, 2], 5), 4),
    (([4, 2, 2, 2, 4, 4, 2, 2], 0), 3),
    (([1], 0), 1),
    (([1, 1, 1, 1], 0), 4),
    (([5, 4, 3, 2, 1], 1), 2),
    (([1, 100], 98), 1),
    (([1, 5, 6, 7, 8, 10, 6, 5, 6], 4), 5),
    (([2, 9, 2, 9, 2, 9], 7), 6),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    assert sol.Solution().longestSubarray(*args) == expected


def test_large_input_runs_fast():
    nums = [i % 1000 for i in range(100_000)]
    assert sol.Solution().longestSubarray(nums, 10) == 11
