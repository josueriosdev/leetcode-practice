"""Tests for 1642. Furthest Building You Can Reach. Returns a 0-indexed building."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (([4, 2, 7, 6, 9, 14, 12], 5, 1), 4),
    (([4, 12, 2, 7, 3, 18, 20, 3, 19], 10, 2), 7),
    (([14, 3, 19, 3], 17, 0), 3),
    (([1, 2], 0, 0), 0),
    (([1, 2], 0, 1), 1),
    (([5, 4, 3, 2, 1], 0, 0), 4),            # going down is free
    (([1, 5, 1, 2, 3, 4, 10000], 4, 1), 5),  # the ladder should move to the big climb
    (([1, 2, 3, 4, 5], 10, 0), 4),
    (([1, 13, 1, 1, 13, 5, 10, 20], 9, 2), 6),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    assert sol.Solution().furthestBuilding(*args) == expected


def test_large_input_runs_fast():
    heights = [i % 2 * 5 for i in range(100_000)]
    assert sol.Solution().furthestBuilding(heights, 100_000, 10_000) == 60_000
