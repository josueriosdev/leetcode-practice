"""Tests for 200. Number of Islands. Grids are written as rows of text for readability."""

import pytest

from common import load_solution

sol = load_solution(__file__)


def grid(*rows):
    return [list(r) for r in rows]


CASES = [
    (grid("11110", "11010", "11000", "00000"), 1),
    (grid("11000", "11000", "00100", "00011"), 3),
    (grid("000", "000"), 0),
    (grid("1"), 1),
    (grid("0"), 0),
    (grid("101", "010", "101"), 5),           # diagonals do not connect
    (grid("10", "01"), 2),
    (grid("111", "001", "111"), 1),           # one snake
    (grid("111", "010", "111"), 1),
    (grid("1", "0", "1", "0", "1"), 3),       # a single column
    (grid("10101"), 3),                       # a single row
    (grid("11111", "10001", "10101", "10001", "11111"), 2),   # a ring around one cell
]


@pytest.mark.parametrize("g, expected", CASES)
def test_cases(g, expected):
    assert sol.Solution().numIslands(g) == expected
