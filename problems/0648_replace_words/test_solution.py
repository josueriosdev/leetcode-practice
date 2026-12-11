"""Tests for 648. Replace Words."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ((["cat", "bat", "rat"], "the cattle was rattled by the battery"), "the cat was rat by the bat"),
    ((["a", "b", "c"], "aadsfasf absbs bbab cadsfafs"), "a a b c"),
    ((["a", "aa", "aaa"], "aaaa aa a"), "a a a"),                  # the shortest root wins
    ((["aaa", "aa", "a"], "aaaa aa a"), "a a a"),                  # however the list is ordered
    ((["catt", "cat", "bat", "rat"], "the cattle was rattled by the battery"), "the cat was rat by the bat"),
    ((["xyz"], "hello world"), "hello world"),
    ((["cat"], "cat cats ca"), "cat cat ca"),
    ((["e", "k", "c", "harqp", "h", "gsafc", "vn", "lqp", "soy", "mr", "x", "iitgm", "sb", "oo", "spj",
       "gwmly", "iu", "z", "f", "ha", "vds", "v", "vpx", "fir", "t", "xo", "ifit"],
      "hihwkhu xk"), "h x"),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    assert sol.Solution().replaceWords(*args) == expected
