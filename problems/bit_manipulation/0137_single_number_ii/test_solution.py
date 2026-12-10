"""Tests for 137. Single Number II. Every value appears three times except one."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ([2, 2, 3, 2], 3),
    ([0, 1, 0, 1, 0, 1, 99], 99),
    ([1], 1),
    ([-1], -1),
    ([-2, -2, 1, 1, 4, 1, 4, 4, -4, -2], -4),     # negative answer
    ([-2, -2, -2, 5], 5),
    ([-2147483648, -2147483648, -2147483648, 7], 7),
    ([5, 5, 5, -2147483648], -2147483648),
    ([2147483647, 0, 0, 0], 2147483647),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_cases(nums, expected):
    assert sol.Solution().singleNumber(list(nums)) == expected
