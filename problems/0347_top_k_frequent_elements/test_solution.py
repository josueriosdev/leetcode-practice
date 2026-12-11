"""Tests for 347. Top K Frequent Elements. The answer may come back in any order."""

import random

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (([1, 1, 1, 2, 2, 3], 2), [1, 2]),
    (([1], 1), [1]),
    (([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2), [1, 2]),
    (([4, 4, 4, -1, -1, 7], 1), [4]),
    (([-1, -1, -2, -2, -2, 3], 2), [-2, -1]),
    (([5, 3, 1, 1, 1, 3, 73, 1], 1), [1]),
    (([1, 2], 2), [1, 2]),                          # k equals the number of distinct values
    (([0, 0, 0, 0], 1), [0]),
    (([3, 0, 1, 0], 1), [0]),
    (([6, 5, 5, 6, 6, 4, 4, 4, 4], 2), [4, 6]),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    nums, k = args
    assert sorted(sol.Solution().topKFrequent(list(nums), k)) == sorted(expected)


def test_large_input():
    nums = [v for v in range(1, 447) for _ in range(v)]
    random.Random(3).shuffle(nums)
    assert sorted(sol.Solution().topKFrequent(nums, 5)) == [442, 443, 444, 445, 446]
