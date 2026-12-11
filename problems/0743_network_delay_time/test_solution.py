"""Tests for 743. Network Delay Time. times[i] = [from, to, travel time]."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2), 2),
    (([[1, 2, 1]], 2, 1), 1),
    (([[1, 2, 1]], 2, 2), -1),                                  # edges are one way
    (([[1, 2, 1], [2, 3, 2], [1, 3, 4]], 3, 1), 3),             # the two-hop route is cheaper
    (([[1, 2, 0]], 2, 1), 0),
    (([[1, 2, 1], [2, 3, 1]], 3, 3), -1),
    (([[1, 2, 5], [1, 2, 1]], 2, 1), 1),                        # parallel edges
    (([[1, 2, 1], [1, 3, 1]], 4, 1), -1),                       # node 4 is unreachable
    (([[1, 2, 1], [2, 3, 1], [3, 4, 1], [1, 4, 5]], 4, 1), 3),
    (([[1, 2, 1], [2, 1, 3]], 2, 2), 3),
    (([[1, 2, 1], [1, 3, 5], [2, 3, 1], [3, 4, 2]], 4, 1), 4),  # the answer is the slowest node
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    times, n, k = args
    assert sol.Solution().networkDelayTime([list(t) for t in times], n, k) == expected
