"""Tests for 300. Longest Increasing Subsequence (strictly increasing)."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ([10, 9, 2, 5, 3, 7, 101, 18], 4),
    ([0, 1, 0, 3, 2, 3], 4),
    ([7, 7, 7, 7, 7, 7, 7], 1),
    ([1], 1),
    ([5, 4, 3, 2, 1], 1),
    ([1, 3, 6, 7, 9, 4, 10, 5, 6], 6),
    ([4, 10, 4, 3, 8, 9], 3),
    ([3, 5, 6, 2, 5, 4, 19, 5, 6, 7, 12], 6),
    ([-2, -1], 2),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_cases(nums, expected):
    assert sol.Solution().lengthOfLIS(nums) == expected


def test_max_size_input():
    assert sol.Solution().lengthOfLIS(list(range(2500))) == 2500
