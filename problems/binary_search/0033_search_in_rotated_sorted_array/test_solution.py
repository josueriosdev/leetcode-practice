"""Tests for 33. Search in Rotated Sorted Array."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (([4, 5, 6, 7, 0, 1, 2], 0), 4),
    (([4, 5, 6, 7, 0, 1, 2], 3), -1),
    (([1], 0), -1),
    (([1], 1), 0),
    (([3, 1], 1), 1),
    (([3, 1], 3), 0),
    (([1, 3], 3), 1),
    (([5, 1, 3], 5), 0),
    (([5, 1, 3], 3), 2),
    (([4, 5, 6, 7, 8, 1, 2, 3], 8), 4),
    (([6, 7, 1, 2, 3, 4, 5], 6), 0),
    (([1, 2, 3, 4, 5, 6, 7], 7), 6),
    (([2, 3, 4, 5, 6, 7, 8, 9, 1], 9), 7),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    assert sol.Solution().search(*args) == expected


@pytest.mark.parametrize("pivot", [0, 1, 2, 7, 13, 19])
def test_every_target_at_every_rotation(pivot):
    base = list(range(0, 40, 2))
    nums = base[pivot:] + base[:pivot]
    for i, x in enumerate(nums):
        assert sol.Solution().search(nums, x) == i
    for x in (-1, 1, 7, 39, 40):
        assert sol.Solution().search(nums, x) == -1
