"""Tests for 875. Koko Eating Bananas."""

import time

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (([3, 6, 7, 11], 8), 4),
    (([30, 11, 23, 4, 20], 5), 30),
    (([30, 11, 23, 4, 20], 6), 23),
    (([1], 1), 1),
    (([1000000000], 999999999), 2),
    (([312884470], 312884469), 2),
    (([1, 1, 1, 1], 4), 1),
    (([1000000000], 1000000000), 1),
    (([2, 2], 2), 2),
    (([2, 2], 3), 2),
    (([2, 2], 4), 1),
    (([9, 8, 7], 100), 1),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    assert sol.Solution().minEatingSpeed(*args) == expected


def test_large_piles_need_a_fast_search():
    piles = [10**9] * 100
    start = time.perf_counter()
    assert sol.Solution().minEatingSpeed(piles, 10**6) == 100_000
    assert time.perf_counter() - start < 0.1, "trying every speed one by one is too slow"
