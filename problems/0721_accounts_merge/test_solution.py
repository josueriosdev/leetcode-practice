"""Tests for 721. Accounts Merge. Accounts may come back in any order, emails must be sorted."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (
        [["John", "johnsmith@mail.com", "john_newyork@mail.com"],
         ["John", "johnsmith@mail.com", "john00@mail.com"],
         ["Mary", "mary@mail.com"],
         ["John", "johnnybravo@mail.com"]],
        [["John", "john00@mail.com", "john_newyork@mail.com", "johnsmith@mail.com"],
         ["Mary", "mary@mail.com"],
         ["John", "johnnybravo@mail.com"]],
    ),
    (
        [["Gabe", "Gabe0@m.co", "Gabe3@m.co", "Gabe1@m.co"],
         ["Kevin", "Kevin3@m.co", "Kevin5@m.co", "Kevin0@m.co"],
         ["Ethan", "Ethan5@m.co", "Ethan4@m.co", "Ethan0@m.co"],
         ["Hanzo", "Hanzo3@m.co", "Hanzo1@m.co", "Hanzo0@m.co"],
         ["Fern", "Fern5@m.co", "Fern1@m.co", "Fern0@m.co"]],
        [["Gabe", "Gabe0@m.co", "Gabe1@m.co", "Gabe3@m.co"],
         ["Kevin", "Kevin0@m.co", "Kevin3@m.co", "Kevin5@m.co"],
         ["Ethan", "Ethan0@m.co", "Ethan4@m.co", "Ethan5@m.co"],
         ["Hanzo", "Hanzo0@m.co", "Hanzo1@m.co", "Hanzo3@m.co"],
         ["Fern", "Fern0@m.co", "Fern1@m.co", "Fern5@m.co"]],
    ),
    (   # same name, no shared email: two different people
        [["John", "a@m.co"], ["John", "b@m.co"]],
        [["John", "a@m.co"], ["John", "b@m.co"]],
    ),
    (   # a later account links two earlier ones
        [["A", "a@m.co", "b@m.co"], ["A", "c@m.co", "d@m.co"], ["A", "b@m.co", "c@m.co"]],
        [["A", "a@m.co", "b@m.co", "c@m.co", "d@m.co"]],
    ),
    (   # repeated email inside one account
        [["A", "x@m.co", "x@m.co"]],
        [["A", "x@m.co"]],
    ),
    (   # a long chain, listed out of order
        [["A", "e@m.co", "f@m.co"], ["A", "a@m.co", "b@m.co"], ["A", "c@m.co", "d@m.co"],
         ["A", "d@m.co", "e@m.co"], ["A", "b@m.co", "c@m.co"]],
        [["A", "a@m.co", "b@m.co", "c@m.co", "d@m.co", "e@m.co", "f@m.co"]],
    ),
]


@pytest.mark.parametrize("accounts, expected", CASES)
def test_cases(accounts, expected):
    out = sol.Solution().accountsMerge([list(a) for a in accounts])
    assert all(acc[1:] == sorted(acc[1:]) for acc in out), "emails inside an account must be sorted"
    assert sorted(out) == sorted(expected)
