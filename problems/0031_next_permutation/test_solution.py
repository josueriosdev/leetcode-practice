"""Tests for 31. Next Permutation. The list must be changed in place."""

import itertools

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ([1, 2, 3], [1, 3, 2]),
    ([3, 2, 1], [1, 2, 3]),                     # the last permutation wraps to the first
    ([1, 1, 5], [1, 5, 1]),
    ([1], [1]),
    ([1, 3, 2], [2, 1, 3]),
    ([2, 3, 1], [3, 1, 2]),
    ([1, 5, 1], [5, 1, 1]),
    ([2, 2, 2], [2, 2, 2]),
    ([1, 2, 3, 6, 5, 4], [1, 2, 4, 3, 5, 6]),
    ([5, 4, 7, 5, 3, 2], [5, 5, 2, 3, 4, 7]),
    ([0, 0, 4, 2, 1, 0], [0, 1, 0, 0, 2, 4]),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_cases(nums, expected):
    nums = list(nums)
    sol.Solution().nextPermutation(nums)
    assert nums == expected


def test_walks_through_every_permutation_in_order():
    perms = list(itertools.permutations([1, 2, 3, 4]))
    nums = [1, 2, 3, 4]
    for expected in perms[1:] + perms[:1]:
        sol.Solution().nextPermutation(nums)
        assert tuple(nums) == expected
