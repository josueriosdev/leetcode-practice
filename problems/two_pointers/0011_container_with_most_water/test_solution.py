"""Tests for 11. Container With Most Water."""

import time

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49),
    ([1, 1], 1),
    ([0, 0], 0),
    ([4, 3, 2, 1, 4], 16),
    ([1, 2, 1], 2),
    ([2, 3, 4, 5, 18, 17, 6], 17),
    ([1, 2, 4, 3], 4),
    ([10, 9, 8, 7, 6, 5, 4, 3, 2, 1], 25),
    ([1, 3, 2, 5, 25, 24, 5], 24),
    ([0, 10000, 10000, 0], 10000),
]


@pytest.mark.parametrize("height, expected", CASES)
def test_cases(height, expected):
    assert sol.Solution().maxArea(list(height)) == expected


def test_large_input_runs_fast():
    n = 100_000
    start = time.perf_counter()
    assert sol.Solution().maxArea([1] * n) == n - 1
    assert time.perf_counter() - start < 1


def test_large_increasing():
    n = 100_000
    height = list(range(1, n + 1))
    expected = max(min(i, n) * (n - i) for i in range(1, n + 1))
    assert sol.Solution().maxArea(height) == expected
