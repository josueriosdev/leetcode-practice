"""Tests for 907. Sum of Subarray Minimums. Answers are mod 10**9 + 7."""

import pytest

from common import load_solution

sol = load_solution(__file__)

MOD = 10**9 + 7

CASES = [
    ([3, 1, 2, 4], 17),
    ([11, 81, 94, 43, 3], 444),
    ([1], 1),
    ([2, 2, 2], 12),                 # equal values, each subarray counted once
    ([1, 2, 3], 10),
    ([3, 2, 1], 10),
    ([2, 1, 2], 8),
    ([71, 55, 82, 55], 593),
]


@pytest.mark.parametrize("arr, expected", CASES)
def test_cases(arr, expected):
    assert sol.Solution().sumSubarrayMins(arr) == expected


def test_large_equal_values_use_the_modulus():
    n = 30_000
    assert sol.Solution().sumSubarrayMins([7] * n) == 7 * (n * (n + 1) // 2) % MOD


def test_large_increasing_runs_fast():
    n = 30_000
    expected = sum((i + 1) * (n - i) for i in range(n)) % MOD
    assert sol.Solution().sumSubarrayMins(list(range(1, n + 1))) == expected
