"""Tests for 78. Subsets."""

import pytest

from common import load_solution

sol = load_solution(__file__)


def norm(subsets):
    return sorted(sorted(s) for s in subsets)


def test_example_1():
    out = sol.Solution().subsets([1, 2, 3])
    assert norm(out) == norm([[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]])


def test_single_element():
    assert norm(sol.Solution().subsets([0])) == [[], [0]]


def test_two_elements():
    assert norm(sol.Solution().subsets([5, -5])) == norm([[], [5], [-5], [5, -5]])


@pytest.mark.parametrize("nums", [[1, 2, 3, 4], [-3, 7, 0, 2, 9], list(range(1, 11))])
def test_larger_inputs_are_complete_and_unique(nums):
    out = sol.Solution().subsets(nums)
    assert len(out) == 2 ** len(nums)                      # nothing missing, nothing extra
    assert len({tuple(sorted(s)) for s in out}) == len(out)  # no duplicates
    assert all(set(s) <= set(nums) and len(set(s)) == len(s) for s in out)


def test_does_not_reuse_one_list_object():
    out = sol.Solution().subsets([1, 2, 3])
    assert len({id(s) for s in out}) == len(out)
