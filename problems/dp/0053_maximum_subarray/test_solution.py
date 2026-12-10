"""Tests for 53. Maximum Subarray."""

import signal

import pytest

from common import load_solution

sol = load_solution(__file__)


@pytest.fixture(autouse=True)
def time_limit():
    """Fail a test that runs past 10 seconds instead of hanging."""
    def stop(*_):
        pytest.fail("ran for more than 10 seconds; is the solution exponential or quadratic?")

    signal.signal(signal.SIGALRM, stop)
    signal.alarm(10)
    yield
    signal.alarm(0)


CASES = [
    ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
    ([1], 1),
    ([5, 4, -1, 7, 8], 23),
    ([-1], -1),
    ([-3, -1, -2], -1),
    ([0, 0, 0], 0),
    ([-2, 0, -1], 0),
    ([2, -1, 2], 3),
    ([8, -19, 5, -4, 20], 21),
    ([-10000, 10000, -10000], 10000),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_cases(nums, expected):
    assert sol.Solution().maxSubArray(list(nums)) == expected


def test_large_input_with_one_good_stretch():
    nums = [-1] * 50_000 + [2] * 1_000 + [-1] * 49_000
    assert sol.Solution().maxSubArray(nums) == 2_000


def test_large_all_negative():
    assert sol.Solution().maxSubArray([-5] * 99_999 + [-1]) == -1
