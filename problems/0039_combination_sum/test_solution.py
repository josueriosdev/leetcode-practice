"""Tests for 39. Combination Sum."""

import pytest

from common import load_solution

sol = load_solution(__file__)


def norm(combos):
    return sorted(sorted(c) for c in combos)


CASES = [
    (([2, 3, 6, 7], 7), [[2, 2, 3], [7]]),
    (([2, 3, 5], 8), [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
    (([2], 1), []),
    (([1], 2), [[1, 1]]),
    (([2, 3], 6), [[2, 2, 2], [3, 3]]),
    (([8, 7, 4, 3], 11), [[3, 4, 4], [3, 8], [4, 7]]),
    (([7, 3, 2], 18), [[2, 2, 2, 2, 2, 2, 2, 2, 2], [2, 2, 2, 2, 2, 2, 3, 3], [2, 2, 2, 2, 3, 7],
                       [2, 2, 2, 3, 3, 3, 3], [2, 2, 7, 7], [2, 3, 3, 3, 7], [3, 3, 3, 3, 3, 3]]),
    (([5], 5), [[5]]),
    (([3, 5], 4), []),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    assert norm(sol.Solution().combinationSum(*args)) == norm(expected)
