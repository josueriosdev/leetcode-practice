"""Tests for 1143. Longest Common Subsequence."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (("abcde", "ace"), 3),
    (("abc", "abc"), 3),
    (("abc", "def"), 0),
    (("a", "a"), 1),
    (("a", "b"), 0),
    (("bsbininm", "jmjkbkjkv"), 1),
    (("ezupkr", "ubmrapg"), 2),
    (("oxcpqrsvwf", "shmtulqrypy"), 2),
    (("abcba", "abcbcba"), 5),
    (("bl", "yby"), 1),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    assert sol.Solution().longestCommonSubsequence(*args) == expected


def test_max_size_input():
    a = "ab" * 500
    assert sol.Solution().longestCommonSubsequence(a, a[::-1]) == 999
