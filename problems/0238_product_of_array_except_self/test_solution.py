"""Tests for 238. Product of Array Except Self."""

import time

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ([1, 2, 3, 4], [24, 12, 8, 6]),
    ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),
    ([2, 3], [3, 2]),
    ([0, 0], [0, 0]),                           # two zeros: everything is zero
    ([0, 4], [4, 0]),
    ([1, 1, 1, 1], [1, 1, 1, 1]),
    ([-2, -3, 4], [-12, -8, 6]),
    ([5, 0, 2, 0, 3], [0, 0, 0, 0, 0]),
    ([2, -1, 3, 0, 4], [0, 0, 0, -24, 0]),
    ([10, -10, 1, -1], [10, -10, 100, -100]),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_cases(nums, expected):
    assert sol.Solution().productExceptSelf(list(nums)) == expected


def test_large_input_runs_fast():
    n = 100_000
    nums = [1] * n
    nums[777] = 2
    expected = [2] * n
    expected[777] = 1
    start = time.perf_counter()
    assert sol.Solution().productExceptSelf(nums) == expected
    assert time.perf_counter() - start < 1


def test_large_input_with_one_zero():
    n = 100_000
    nums = [-1] * n
    nums[5] = 0
    expected = [0] * n
    expected[5] = (-1) ** (n - 1)
    assert sol.Solution().productExceptSelf(nums) == expected


def test_large_all_zeros_runs_fast():
    n = 100_000
    start = time.perf_counter()
    assert sol.Solution().productExceptSelf([0] * n) == [0] * n
    assert time.perf_counter() - start < 1
