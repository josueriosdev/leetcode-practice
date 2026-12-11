"""Tests for 71. Simplify Path."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ("/home/", "/home"),
    ("/home//foo/", "/home/foo"),
    ("/home/user/Documents/../Pictures", "/home/user/Pictures"),
    ("/../", "/"),
    ("/.../a/../b/c/../d/./", "/.../b/d"),
    ("/a/./b/../../c/", "/c"),
    ("/", "/"),
    ("/...", "/..."),
    ("/a//b////c/d//././/..", "/a/b/c"),
    ("/..hidden", "/..hidden"),
    ("/a/../../b", "/b"),
    ("/._/a_b/.", "/._/a_b"),
    ("/a/b/c/../../..", "/"),
]


@pytest.mark.parametrize("path, expected", CASES)
def test_cases(path, expected):
    assert sol.Solution().simplifyPath(path) == expected
