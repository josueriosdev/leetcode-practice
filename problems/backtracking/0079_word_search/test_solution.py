"""Tests for 79. Word Search."""

import copy

import pytest

from common import load_solution

sol = load_solution(__file__)

BOARD = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]

CASES = [
    (BOARD, "ABCCED", True),
    (BOARD, "SEE", True),
    (BOARD, "ABCB", False),                      # would reuse the B
    ([["a"]], "a", True),
    ([["a"]], "b", False),
    ([["a", "a"]], "aaa", False),                # word longer than the board
    ([["C", "A", "A"], ["A", "A", "A"], ["B", "C", "D"]], "AAB", True),
    ([["A", "B"], ["C", "D"]], "ACDB", True),    # goes down, right, then up
    ([["A", "B"], ["C", "D"]], "ABDC", True),
    ([["A", "B"], ["C", "D"]], "ADCB", False),   # A and D only touch diagonally
    ([["a", "b"], ["c", "d"]], "ABCD", False),   # case matters
    ([["A", "A", "A", "A", "A", "A"]] * 5 + [["A", "A", "A", "A", "A", "B"]], "A" * 14 + "B", False),
]


@pytest.mark.parametrize("board, word, expected", CASES)
def test_cases(board, word, expected):
    assert sol.Solution().exist(copy.deepcopy(board), word) is expected


def test_board_is_left_as_it_was():
    board = copy.deepcopy(BOARD)
    sol.Solution().exist(board, "ABCCED")
    assert board == BOARD
