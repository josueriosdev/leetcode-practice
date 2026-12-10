"""Tests for 49. Group Anagrams. Groups, and words inside a group, may come back in any order."""

import pytest

from common import load_solution

sol = load_solution(__file__)


def norm(groups):
    return sorted(sorted(g) for g in groups)


CASES = [
    (["eat", "tea", "tan", "ate", "nat", "bat"], [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]),
    ([""], [[""]]),
    (["ad", "bc"], [["ad"], ["bc"]]),
    (["a"], [["a"]]),
    (["", ""], [["", ""]]),
    (["", "b"], [[""], ["b"]]),
    (["ab", "ba", "abc", "cab", "bca", "c"], [["ab", "ba"], ["abc", "bca", "cab"], ["c"]]),
    (["aab", "aba", "abb"], [["aab", "aba"], ["abb"]]),         # same letters, different counts
    (["abc", "abc"], [["abc", "abc"]]),                         # duplicates stay
    (["ac", "c"], [["ac"], ["c"]]),
    (["bdddddddddd", "bbbbbbbbbbc"], [["bbbbbbbbbbc"], ["bdddddddddd"]]),
]


@pytest.mark.parametrize("strs, expected", CASES)
def test_cases(strs, expected):
    assert norm(sol.Solution().groupAnagrams(list(strs))) == norm(expected)


def test_large_input():
    words = ["abcdefghij"[i % 10:] + "abcdefghij"[:i % 10] for i in range(10_000)]
    out = sol.Solution().groupAnagrams(words)
    assert len(out) == 1 and len(out[0]) == 10_000
