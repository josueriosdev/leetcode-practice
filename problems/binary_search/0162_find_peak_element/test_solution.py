"""Tests for 162. Find Peak Element. Any peak is accepted."""

import pytest

from common import load_solution

sol = load_solution(__file__)


def is_peak(nums, i):
    left = nums[i - 1] if i > 0 else float("-inf")
    right = nums[i + 1] if i < len(nums) - 1 else float("-inf")
    return 0 <= i < len(nums) and left < nums[i] > right


CASES = [
    [1, 2, 3, 1],
    [1, 2, 1, 3, 5, 6, 4],
    [1],
    [1, 2],
    [2, 1],
    [3, 2, 1],
    [1, 2, 3],
    [5, 10, 20, 15],
    [10, 20, 15, 2, 23, 90, 67],
    [-2147483648],
    [-2147483648, -2147483647],
    [1, 3, 2, 4, 3, 5, 4],
]


@pytest.mark.parametrize("nums", CASES)
def test_cases(nums):
    i = sol.Solution().findPeakElement(list(nums))
    assert isinstance(i, int) and 0 <= i < len(nums)
    assert is_peak(nums, i)


@pytest.mark.parametrize("peak", [0, 1, 500, 998, 999])
def test_long_mountain(peak):
    n = 1000
    nums = [i for i in range(peak + 1)] + [peak - j for j in range(1, n - peak)]
    i = sol.Solution().findPeakElement(nums)
    assert i == peak
