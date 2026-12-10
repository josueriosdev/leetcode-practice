"""Tests for 1584. Min Cost to Connect All Points. Cost is Manhattan distance."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]], 20),
    ([[3, 12], [-2, 5], [-4, 1]], 18),
    ([[0, 0]], 0),
    ([[0, 0], [1, 1]], 2),
    ([[-1000000, -1000000], [1000000, 1000000]], 4000000),
    ([[0, 0], [1, 0], [2, 0], [3, 0]], 3),
    ([[0, 0], [1, 1], [1, 0], [-1, 1]], 4),
    ([[2, -3], [-17, -8], [13, 8], [-17, -15]], 53),
]


@pytest.mark.parametrize("points, expected", CASES)
def test_cases(points, expected):
    assert sol.Solution().minCostConnectPoints([list(p) for p in points]) == expected
