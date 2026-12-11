"""Tests for 974. Subarray Sums Divisible by K."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (([4, 5, 0, -2, -3, 1], 5), 7),
    (([5], 9), 0),
    (([5], 5), 1),
    (([-1, 2, 9], 2), 2),            # negative numbers
    (([-5], 5), 1),
    (([0, 0, 0], 3), 6),
    (([2, -2, 2, -4], 6), 2),
    (([1, 2, 3], 7), 0),
    (([7, 7, 7, 7], 7), 10),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    assert sol.Solution().subarraysDivByK(*args) == expected


def test_large_input_runs_fast():
    nums = [3] * 30_000
    assert sol.Solution().subarraysDivByK(nums, 3) == 30_000 * 30_001 // 2
