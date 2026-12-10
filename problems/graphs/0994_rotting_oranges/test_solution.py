"""Tests for 994. Rotting Oranges. 0 empty, 1 fresh, 2 rotten."""

import copy

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ([[2, 1, 1], [1, 1, 0], [0, 1, 1]], 4),
    ([[2, 1, 1], [0, 1, 1], [1, 0, 1]], -1),      # the bottom-left orange is cut off
    ([[0, 2]], 0),
    ([[0]], 0),
    ([[1]], -1),
    ([[2]], 0),
    ([[2, 1]], 1),
    ([[1, 2]], 1),
    ([[2, 1, 1], [1, 1, 1], [0, 1, 2]], 2),       # two sources spread at once
    ([[2, 2], [1, 1], [0, 0], [2, 0]], 1),
    ([[1, 1, 1], [1, 1, 1], [1, 1, 2]], 4),
    ([[2, 0, 1]], -1),                             # an empty cell blocks the spread
]


@pytest.mark.parametrize("grid, expected", CASES)
def test_cases(grid, expected):
    assert sol.Solution().orangesRotting(copy.deepcopy(grid)) == expected
