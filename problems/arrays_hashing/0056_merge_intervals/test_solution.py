"""Tests for 56. Merge Intervals. The merged intervals may come back in any order."""

import random

import pytest

from common import load_solution

sol = load_solution(__file__)


def norm(intervals):
    return sorted(list(i) for i in intervals)


CASES = [
    ([[1, 3], [2, 6], [8, 10], [15, 18]], [[1, 6], [8, 10], [15, 18]]),
    ([[1, 4], [4, 5]], [[1, 5]]),                       # touching counts as overlapping
    ([[4, 7], [1, 4]], [[1, 7]]),                       # input is not sorted
    ([[1, 1]], [[1, 1]]),
    ([[1, 4], [2, 3]], [[1, 4]]),                       # one inside another
    ([[1, 4], [0, 0]], [[0, 0], [1, 4]]),
    ([[2, 3], [4, 5], [6, 7], [8, 9], [1, 10]], [[1, 10]]),
    ([[1, 2], [3, 4], [5, 6]], [[1, 2], [3, 4], [5, 6]]),
    ([[0, 0], [0, 0], [0, 0]], [[0, 0]]),
    ([[1, 5], [2, 3], [4, 8], [9, 9], [10, 12], [12, 12]], [[1, 8], [9, 9], [10, 12]]),
]


@pytest.mark.parametrize("intervals, expected", CASES)
def test_cases(intervals, expected):
    assert norm(sol.Solution().merge([list(i) for i in intervals])) == norm(expected)


def test_large_chain_merges_into_one():
    n = 10_000
    intervals = [[i, i + 1] for i in range(n)]
    random.Random(1).shuffle(intervals)
    assert norm(sol.Solution().merge(intervals)) == [[0, n]]


def test_large_disjoint_stays_apart():
    n = 10_000
    intervals = [[2 * i, 2 * i + 1] for i in range(n)]
    random.Random(2).shuffle(intervals)
    assert norm(sol.Solution().merge(intervals)) == [[2 * i, 2 * i + 1] for i in range(n)]
