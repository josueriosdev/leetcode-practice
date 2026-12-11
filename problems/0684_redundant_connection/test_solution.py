"""Tests for 684. Redundant Connection."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ([[1, 2], [1, 3], [2, 3]], [2, 3]),
    ([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]], [1, 4]),
    ([[1, 2], [2, 3], [1, 3]], [1, 3]),
    ([[1, 4], [3, 4], [1, 3], [1, 2], [4, 5]], [1, 3]),
    ([[3, 4], [1, 2], [2, 4], [3, 5], [2, 5]], [2, 5]),
    ([[1, 2], [2, 3], [3, 4], [4, 5], [5, 1]], [5, 1]),     # the closing edge of a ring
    ([[1, 2], [3, 4], [2, 3], [1, 4]], [1, 4]),              # two pieces join, then a cycle
    ([[1, 5], [3, 4], [3, 5], [4, 5], [2, 4]], [4, 5]),      # the last edge that closes a cycle
]


@pytest.mark.parametrize("edges, expected", CASES)
def test_cases(edges, expected):
    assert sol.Solution().findRedundantConnection([list(e) for e in edges]) == expected
