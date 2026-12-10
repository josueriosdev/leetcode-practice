"""Level 1: numbers, formulas, empty cells."""

from common import load_practical

sol = load_practical(__file__)


def sheet():
    return sol.Spreadsheet()


def test_number():
    s = sheet()
    s.set_cell("A1", 3)
    assert s.get_cell("A1") == 3


def test_negative_number():
    s = sheet()
    s.set_cell("A1", -4)
    assert s.get_cell("A1") == -4


def test_empty_cell_is_zero():
    assert sheet().get_cell("D4") == 0


def test_formula_with_cells_and_numbers():
    s = sheet()
    s.set_cell("A1", 3)
    s.set_cell("B1", "=A1+4")
    assert s.get_cell("B1") == 7


def test_formula_of_only_a_number():
    s = sheet()
    s.set_cell("A1", "=7")
    assert s.get_cell("A1") == 7


def test_spaces_anywhere_after_equals():
    s = sheet()
    s.set_cell("A1", 3)
    s.set_cell("B1", "=A1+4")
    s.set_cell("C12", "= A1 + B1 + Z9 ")
    assert s.get_cell("C12") == 10


def test_formula_refers_to_empty_cell():
    s = sheet()
    s.set_cell("B2", "=A1+5")
    assert s.get_cell("B2") == 5


def test_same_cell_twice():
    s = sheet()
    s.set_cell("A1", 6)
    s.set_cell("B1", "=A1+A1+A1")
    assert s.get_cell("B1") == 18


def test_multi_digit_rows_and_numbers():
    s = sheet()
    s.set_cell("B12", 100)
    s.set_cell("B1", 1)
    s.set_cell("Z99", "=B12+B1+250")
    assert s.get_cell("Z99") == 351


def test_replace_formula_with_number():
    s = sheet()
    s.set_cell("A1", "=5+5")
    s.set_cell("A1", 3)
    assert s.get_cell("A1") == 3


def test_formula_with_negative_cell_value():
    s = sheet()
    s.set_cell("A1", -10)
    s.set_cell("A2", "=A1+3")
    assert s.get_cell("A2") == -7
