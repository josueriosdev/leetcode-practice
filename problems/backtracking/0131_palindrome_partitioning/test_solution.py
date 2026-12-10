"""Tests for 131. Palindrome Partitioning."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ("aab", [["a", "a", "b"], ["aa", "b"]]),
    ("a", [["a"]]),
    ("abc", [["a", "b", "c"]]),
    ("aaa", [["a", "a", "a"], ["a", "aa"], ["aa", "a"], ["aaa"]]),
    ("abba", [["a", "b", "b", "a"], ["a", "bb", "a"], ["abba"]]),
    ("aba", [["a", "b", "a"], ["aba"]]),
    ("ab", [["a", "b"]]),
]


@pytest.mark.parametrize("s, expected", CASES)
def test_cases(s, expected):
    assert sorted(sol.Solution().partition(s)) == sorted(expected)


def test_longer_string_every_part_is_a_palindrome():
    s = "racecarannakayak"
    out = sol.Solution().partition(s)
    assert len({tuple(p) for p in out}) == len(out)
    for parts in out:
        assert "".join(parts) == s
        assert all(p == p[::-1] for p in parts)
    assert ["racecar", "anna", "kayak"] in out
    assert ["r", "a", "c", "e", "c", "a", "r", "a", "n", "n", "a", "k", "a", "y", "a", "k"] in out
