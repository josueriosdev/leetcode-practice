"""Tests for 394. Decode String."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ("3[a]2[bc]", "aaabcbc"),
    ("3[a2[c]]", "accaccacc"),
    ("2[abc]3[cd]ef", "abcabccdcdcdef"),
    ("abc", "abc"),
    ("10[a]", "a" * 10),
    ("a2[b3[c]]d", "abcccbcccd"),
    ("1[x]", "x"),
    ("2[a]2[b]2[c]", "aabbcc"),
    ("ab3[c]de", "abcccde"),
    ("3[z]2[2[y]pq4[2[jk]e1[f]]]ef",
     "zzz" + ("yypq" + "jkjkef" * 4) * 2 + "ef"),
    ("2[2[2[a]]]", "a" * 8),
]


@pytest.mark.parametrize("s, expected", CASES)
def test_cases(s, expected):
    assert sol.Solution().decodeString(s) == expected


def test_large_repeat_counts():
    assert sol.Solution().decodeString("100[leetcode]") == "leetcode" * 100
    assert sol.Solution().decodeString("300[a]300[b]") == "a" * 300 + "b" * 300
