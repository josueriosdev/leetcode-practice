"""Tests for 75. Sort Colors. The list must be sorted in place."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    [2, 0, 2, 1, 1, 0],
    [2, 0, 1],
    [0],
    [1],
    [2, 2, 2],
    [1, 0],
    [2, 1, 0, 0, 1, 2, 0],
    [0, 0, 1, 1, 2, 2],
    [2, 2, 1, 1, 0, 0],
]


@pytest.mark.parametrize("nums", CASES)
def test_cases(nums):
    nums = list(nums)
    expected = sorted(nums)
    same_list = nums
    sol.Solution().sortColors(nums)
    assert nums is same_list
    assert nums == expected
