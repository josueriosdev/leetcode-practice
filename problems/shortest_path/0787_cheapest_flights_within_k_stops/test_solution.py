"""Tests for 787. Cheapest Flights Within K Stops. flights[i] = [from, to, price]."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ((4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1), 700),
    ((3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1), 200),
    ((3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0), 500),
    ((3, [[0, 1, 100], [1, 2, 100]], 0, 2, 0), -1),
    ((2, [[1, 0, 5]], 0, 1, 1), -1),                                  # flights are one way
    ((4, [[0, 1, 1], [0, 2, 5], [1, 2, 1], [2, 3, 1]], 0, 3, 1), 6),  # the cheapest route has too many stops
    ((5, [[0, 1, 5], [1, 2, 5], [0, 3, 2], [3, 1, 2], [1, 4, 1], [4, 2, 1]], 0, 2, 2), 7),
    ((3, [[0, 1, 2], [1, 2, 1], [2, 0, 10]], 1, 2, 1), 1),
    ((4, [[0, 1, 1], [0, 2, 1], [1, 3, 5], [2, 3, 2]], 0, 3, 5), 3),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    n, flights, src, dst, k = args
    assert sol.Solution().findCheapestPrice(n, [list(f) for f in flights], src, dst, k) == expected
