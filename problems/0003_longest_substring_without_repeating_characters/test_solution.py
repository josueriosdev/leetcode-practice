"""Tests for 3. Longest Substring Without Repeating Characters."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ("abcabcbb", 3),
    ("bbbbb", 1),
    ("pwwkew", 3),
    ("", 0),
    (" ", 1),
    ("au", 2),
    ("dvdf", 3),
    ("abba", 2),
    ("tmmzuxt", 5),
    ("abcdefg", 7),
    ("a b c!a", 5),
    ("aab", 2),
]


@pytest.mark.parametrize("s, expected", CASES)
def test_cases(s, expected):
    assert sol.Solution().lengthOfLongestSubstring(s) == expected


def test_long_input_with_every_printable_character():
    s = "".join(chr(32 + i % 95) for i in range(50_000))
    assert sol.Solution().lengthOfLongestSubstring(s) == 95
