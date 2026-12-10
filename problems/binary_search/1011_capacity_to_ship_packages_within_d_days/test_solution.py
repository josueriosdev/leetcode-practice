"""Tests for 1011. Capacity To Ship Packages Within D Days."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5), 15),
    (([3, 2, 2, 4, 1, 4], 3), 6),
    (([1, 2, 3, 1, 1], 4), 3),
    (([10], 1), 10),
    (([1, 1, 1, 1], 4), 1),
    (([1, 1, 1, 1], 1), 4),
    (([5, 5, 5], 2), 10),
    (([1, 2, 3, 500], 2), 500),          # the heaviest package sets the floor
    (([7, 2, 5, 10, 8], 2), 18),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    assert sol.Solution().shipWithinDays(*args) == expected


def test_large_input_runs_fast():
    weights = [500] * 50_000
    assert sol.Solution().shipWithinDays(weights, 1) == 25_000_000
