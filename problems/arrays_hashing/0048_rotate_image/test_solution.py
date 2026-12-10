"""Tests for 48. Rotate Image. The matrix must be rotated in place."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
    ([[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]],
     [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]),
    ([[1]], [[1]]),
    ([[1, 2], [3, 4]], [[3, 1], [4, 2]]),
    ([[-1, -2], [-3, -4]], [[-3, -1], [-4, -2]]),
    ([[1, 1], [1, 1]], [[1, 1], [1, 1]]),
]


@pytest.mark.parametrize("matrix, expected", CASES)
def test_cases(matrix, expected):
    m = [list(r) for r in matrix]
    sol.Solution().rotate(m)
    assert m == expected


def test_rotates_the_existing_rows_in_place():
    m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    rows = sorted(map(id, m))
    sol.Solution().rotate(m)
    assert m == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    assert sorted(map(id, m)) == rows, "rotate the rows you were given; do not build new ones"


def test_largest_size():
    n = 20
    m = [[r * n + c for c in range(n)] for r in range(n)]
    expected = [[(n - 1 - c) * n + r for c in range(n)] for r in range(n)]
    sol.Solution().rotate(m)
    assert m == expected


def test_four_rotations_give_the_original():
    m = [[r * 5 + c for c in range(5)] for r in range(5)]
    original = [list(r) for r in m]
    for _ in range(4):
        sol.Solution().rotate(m)
    assert m == original
