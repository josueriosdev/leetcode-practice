"""Tests for 310. Minimum Height Trees. Roots can come back in any order."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ((4, [[1, 0], [1, 2], [1, 3]]), [1]),
    ((6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]]), [3, 4]),
    ((1, []), [0]),
    ((2, [[0, 1]]), [0, 1]),
    ((5, [[0, 1], [1, 2], [2, 3], [3, 4]]), [2]),
    ((6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]]), [2, 3]),
    ((7, [[0, 1], [1, 2], [1, 3], [2, 4], [3, 5], [4, 6]]), [1, 2]),
    ((3, [[0, 1], [0, 2]]), [0]),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    n, edges = args
    assert sorted(sol.Solution().findMinHeightTrees(n, [list(e) for e in edges])) == expected


def test_long_path_runs_fast():
    n = 20_001
    edges = [[i, i + 1] for i in range(n - 1)]
    assert sol.Solution().findMinHeightTrees(n, edges) == [10_000]
