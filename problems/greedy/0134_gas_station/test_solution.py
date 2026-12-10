"""Tests for 134. Gas Station."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), 3),
    (([2, 3, 4], [3, 4, 3]), -1),
    (([5], [4]), 0),
    (([2], [2]), 0),
    (([1], [2]), -1),
    (([5, 1, 2, 3, 4], [4, 4, 1, 5, 1]), 4),
    (([3, 1, 1], [1, 2, 2]), 0),
    (([1, 2], [2, 1]), 1),
    (([4, 5, 2, 6, 5, 3], [3, 2, 7, 3, 2, 9]), -1),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    assert sol.Solution().canCompleteCircuit(*args) == expected


def test_large_input_runs_fast():
    n = 100_000
    gas, cost = [1] * n, [1] * n
    gas[-1], cost[-2] = 2, 2
    assert sol.Solution().canCompleteCircuit(gas, cost) == n - 1
