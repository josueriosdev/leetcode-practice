"""Tests for 42. Trapping Rain Water."""

import time

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
    ([4, 2, 0, 3, 2, 5], 9),
    ([1], 0),
    ([3, 3], 0),
    ([5, 4, 3, 2, 1], 0),                       # always going down
    ([1, 2, 3, 4, 5], 0),                       # always going up
    ([3, 0, 3], 3),
    ([5, 0, 0, 0, 2], 6),                       # outer walls of different heights
    ([2, 0, 5, 0, 2], 4),
    ([0, 0, 0], 0),
    ([4, 2, 3], 1),
    ([5, 2, 1, 2, 1, 5], 14),
]


@pytest.mark.parametrize("height, expected", CASES)
def test_cases(height, expected):
    assert sol.Solution().trap(list(height)) == expected


def test_large_input_runs_fast():
    n = 20_000
    height = [100_000] + [0] * (n - 2) + [100_000]
    start = time.perf_counter()
    assert sol.Solution().trap(height) == 100_000 * (n - 2)
    assert time.perf_counter() - start < 1


def test_large_pyramid_holds_nothing():
    height = list(range(10_000)) + list(range(9_998, -1, -1))
    assert sol.Solution().trap(height) == 0
