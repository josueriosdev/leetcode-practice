"""Level 3: circular references are rejected and change nothing."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def sheet():
    return sol.Spreadsheet()


def test_self_reference():
    s = sheet()
    with pytest.raises(ValueError):
        s.set_cell("A1", "=A1+1")
    assert s.get_cell("A1") == 0
    s.set_cell("A1", 3)
    assert s.get_cell("A1") == 3


def test_two_cell_cycle_keeps_old_value():
    s = sheet()
    s.set_cell("A1", 5)
    s.set_cell("B1", "=A1")
    with pytest.raises(ValueError):
        s.set_cell("A1", "=B1")
    assert s.get_cell("A1") == 5
    s.set_cell("A1", 6)
    assert s.get_cell("B1") == 6


def test_long_cycle():
    s = sheet()
    s.set_cell("A1", 1)
    s.set_cell("B1", "=A1+1")
    s.set_cell("C1", "=B1+1")
    s.set_cell("D1", "=C1+1")
    with pytest.raises(ValueError):
        s.set_cell("A1", "=D1+1")
    assert [s.get_cell(c) for c in ("A1", "B1", "C1", "D1")] == [1, 2, 3, 4]


def test_rejected_formula_keeps_old_formula():
    s = sheet()
    s.set_cell("A1", 1)
    s.set_cell("C1", "=A1+1")
    s.set_cell("B1", "=C1")
    with pytest.raises(ValueError):
        s.set_cell("C1", "=A1+B1")
    s.set_cell("A1", 10)
    assert s.get_cell("C1") == 11
    assert s.get_cell("B1") == 11


def test_rejected_call_does_not_leave_new_links_behind():
    s = sheet()
    s.set_cell("B1", "=A1")
    with pytest.raises(ValueError):
        s.set_cell("A1", "=B1+C1")
    s.set_cell("C1", 50)
    assert s.get_cell("A1") == 0
    assert s.get_cell("B1") == 0
    s.set_cell("A1", 2)
    assert s.get_cell("B1") == 2


def test_diamond_is_not_a_cycle():
    s = sheet()
    s.set_cell("A1", 1)
    s.set_cell("B1", "=A1")
    s.set_cell("C1", "=A1")
    s.set_cell("D1", "=B1+C1+A1")
    assert s.get_cell("D1") == 3


def test_cycle_becomes_possible_only_while_formulas_link():
    s = sheet()
    s.set_cell("A1", "=B1")
    s.set_cell("A1", 7)
    s.set_cell("B1", "=A1")
    assert s.get_cell("B1") == 7


def test_cycle_through_a_cell_set_later():
    s = sheet()
    s.set_cell("B1", "=C1")
    s.set_cell("C1", "=D1")
    with pytest.raises(ValueError):
        s.set_cell("D1", "=B1")
    s.set_cell("D1", 4)
    assert s.get_cell("B1") == 4


def test_number_never_creates_a_cycle():
    s = sheet()
    s.set_cell("A1", 1)
    s.set_cell("B1", "=A1")
    s.set_cell("A1", 2)
    s.set_cell("B1", 3)
    s.set_cell("A1", "=B1")
    assert s.get_cell("A1") == 3


def test_formula_that_used_a_cell_twice_lets_go_of_it():
    s = sheet()
    s.set_cell("C1", 4)
    s.set_cell("B1", "=A1+A1")
    s.set_cell("B1", "=C1")
    s.set_cell("A1", "=B1")
    assert s.get_cell("A1") == 4
