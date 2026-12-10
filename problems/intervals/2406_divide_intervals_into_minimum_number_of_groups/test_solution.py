"""Tests for 2406. Divide Intervals Into Minimum Number of Groups. Intervals are inclusive."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ([[5, 10], [6, 8], [1, 5], [2, 3], [1, 10]], 3),
    ([[1, 3], [5, 6], [8, 10], [11, 13]], 1),
    ([[1, 1]], 1),
    ([[1, 5], [5, 10]], 2),                   # sharing an endpoint counts as overlap
    ([[1, 2], [3, 4]], 1),
    ([[1, 10], [1, 10], [1, 10]], 3),
    ([[1, 3], [2, 4], [3, 5], [4, 6]], 3),
    ([[4, 6], [1, 2], [2, 4]], 2),
]


@pytest.mark.parametrize("intervals, expected", CASES)
def test_cases(intervals, expected):
    assert sol.Solution().minGroups([list(i) for i in intervals]) == expected


def test_large_input_runs_fast():
    intervals = [[i, i + 9] for i in range(1, 100_001)]
    assert sol.Solution().minGroups(intervals) == 10
