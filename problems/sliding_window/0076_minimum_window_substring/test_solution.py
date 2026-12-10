"""Tests for 76. Minimum Window Substring. Every case has a unique answer."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (("ADOBECODEBANC", "ABC"), "BANC"),
    (("a", "a"), "a"),
    (("a", "aa"), ""),
    (("ab", "b"), "b"),
    (("aa", "aa"), "aa"),
    (("bba", "ab"), "ba"),
    (("abc", "cba"), "abc"),
    (("cabwefgewcwaefgcf", "cae"), "cwae"),
    (("a", "A"), ""),
    (("aaflslflsldkalskaaa", "aaa"), "aaa"),
    (("xyz", "w"), ""),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    assert sol.Solution().minWindow(*args) == expected


def test_long_input():
    s = "a" * 50_000 + "b" + "a" * 49_998 + "c"
    assert sol.Solution().minWindow(s, "bc") == s[50_000:]
