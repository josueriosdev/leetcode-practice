"""Tests for 23. Merge k Sorted Lists. Lists are written as Python lists."""

import random

import pytest

from common import load_solution
from common.structures import build_list, list_values

sol = load_solution(__file__)

CASES = [
    [[1, 4, 5], [1, 3, 4], [2, 6]],
    [],
    [[]],
    [[], [1]],
    [[1], [0]],
    [[], [], []],
    [[-10, -5, 0], [-7, 0, 3]],
    [[1, 1, 1], [1, 1], [1]],
    [[5]],
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
    [[7, 8, 9], [1, 2, 3], [4, 5, 6]],
]


def merge(lists):
    heads = [build_list(values, sol.ListNode) for values in lists]
    return list_values(sol.Solution().mergeKLists(heads))


@pytest.mark.parametrize("lists", CASES)
def test_cases(lists):
    assert merge(lists) == sorted(v for values in lists for v in values)


def test_many_short_lists():
    rng = random.Random(3)
    lists = [sorted(rng.randint(-10_000, 10_000) for _ in range(rng.randint(0, 2))) for _ in range(10_000)]
    assert merge(lists) == sorted(v for values in lists for v in values)


def test_few_long_lists():
    rng = random.Random(4)
    lists = [sorted(rng.randint(-10_000, 10_000) for _ in range(500)) for _ in range(20)]
    assert merge(lists) == sorted(v for values in lists for v in values)
