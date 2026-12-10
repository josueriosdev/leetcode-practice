"""Tests for 5. Longest Palindromic Substring. Any longest palindrome is accepted."""

import random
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
    ("babad", 3),
    ("cbbd", 2),
    ("a", 1),
    ("ac", 1),
    ("racecar", 7),
    ("aaaa", 4),
    ("abacdfgdcaba", 3),
    ("forgeeksskeegfor", 10),
    ("abb", 2),
    ("bb", 2),
    ("aacabdkacaa", 3),
    ("x1y1x", 5),
]


def check(s, expected_length):
    got = sol.Solution().longestPalindrome(s)
    assert got in s
    assert got == got[::-1]
    assert len(got) == expected_length


@pytest.mark.parametrize("s, expected_length", CASES)
def test_cases(s, expected_length):
    check(s, expected_length)


def test_longest_input_all_the_same():
    check("a" * 1000, 1000)


def test_longest_input_random():
    rng = random.Random(11)
    check("".join(rng.choice("ab") for _ in range(1000)), 23)
