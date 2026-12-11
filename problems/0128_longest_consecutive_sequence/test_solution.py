"""Tests for 128. Longest Consecutive Sequence. Must run in about O(n)."""

import random
import time

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ([100, 4, 200, 1, 3, 2], 4),
    ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
    ([1, 0, 1, 2], 3),
    ([], 0),
    ([5], 1),
    ([1, 1, 1], 1),                         # duplicates do not lengthen a run
    ([-3, -2, -1, 0, 10], 4),
    ([9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6], 7),
    ([10, 20, 30], 1),
    ([-1000000000, 1000000000], 1),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_cases(nums, expected):
    assert sol.Solution().longestConsecutive(list(nums)) == expected


def test_large_input_runs_fast():
    nums = list(range(-50_000, 50_000))
    random.Random(4).shuffle(nums)
    start = time.perf_counter()
    assert sol.Solution().longestConsecutive(nums) == 100_000
    assert time.perf_counter() - start < 1


def test_many_short_runs_run_fast():
    nums = [x for i in range(25_000) for x in (4 * i, 4 * i + 1)] * 2
    start = time.perf_counter()
    assert sol.Solution().longestConsecutive(nums) == 2
    assert time.perf_counter() - start < 1


def test_many_repeats_of_a_run_start_run_fast():
    nums = list(range(10_000)) + [0] * 10_000
    start = time.perf_counter()
    assert sol.Solution().longestConsecutive(nums) == 10_000
    assert time.perf_counter() - start < 1.0
