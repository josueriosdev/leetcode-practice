"""Tests for 15. 3Sum. Triplets, and numbers inside a triplet, may come back in any order."""

import random
import time

import pytest

from common import load_solution

sol = load_solution(__file__)


def norm(triplets):
    return sorted(tuple(sorted(t)) for t in triplets)


CASES = [
    ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),
    ([0, 1, 1], []),
    ([0, 0, 0], [[0, 0, 0]]),
    ([0, 0, 0, 0], [[0, 0, 0]]),                    # no duplicate triplets
    ([1, 2, -2, -1], []),
    ([-2, 0, 1, 1, 2], [[-2, 0, 2], [-2, 1, 1]]),
    ([-1, 0, 1, 0], [[-1, 0, 1]]),
    ([3, 0, -2, -1, 1, 2], [[-2, -1, 3], [-2, 0, 2], [-1, 0, 1]]),
    ([-4, -2, -2, -2, 0, 1, 2, 2, 2, 3, 3, 4, 4, 6, 6],
     [[-4, -2, 6], [-4, 0, 4], [-4, 1, 3], [-4, 2, 2], [-2, -2, 4], [-2, 0, 2]]),
    ([1, 1, 1], []),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_cases(nums, expected):
    out = sol.Solution().threeSum(list(nums))
    assert len(out) == len(set(tuple(sorted(t)) for t in out)), "no duplicate triplets"
    assert norm(out) == norm(expected)


def test_large_input_runs_fast():
    nums = [v for v in (-2, -1, 0, 1, 2) for _ in range(600)]
    random.Random(5).shuffle(nums)
    start = time.perf_counter()
    out = sol.Solution().threeSum(nums)
    assert norm(out) == norm([[-2, 0, 2], [-2, 1, 1], [-1, -1, 2], [-1, 0, 1], [0, 0, 0]])
    assert time.perf_counter() - start < 1
