"""Level 2: changes flow through formulas."""

from common import load_practical

sol = load_practical(__file__)


def sheet():
    return sol.Spreadsheet()


def test_direct_dependent_updates():
    s = sheet()
    s.set_cell("A1", 1)
    s.set_cell("B1", "=A1+1")
    s.set_cell("A1", 5)
    assert s.get_cell("B1") == 6


def test_chain_updates():
    s = sheet()
    s.set_cell("A1", 1)
    s.set_cell("B1", "=A1+1")
    s.set_cell("C1", "=B1+1")
    s.set_cell("D1", "=C1+1")
    s.set_cell("A1", 100)
    assert [s.get_cell(c) for c in ("A1", "B1", "C1", "D1")] == [100, 101, 102, 103]


def test_diamond():
    s = sheet()
    s.set_cell("A1", 1)
    s.set_cell("B1", "=A1+1")
    s.set_cell("C1", "=A1+2")
    s.set_cell("D1", "=B1+C1")
    s.set_cell("A1", 10)
    assert s.get_cell("D1") == 23


def test_example_from_the_level():
    s = sheet()
    s.set_cell("A1", 1)
    s.set_cell("B1", "=A1+1")
    s.set_cell("C1", "=B1+B1")
    assert s.get_cell("C1") == 4
    s.set_cell("A1", 10)
    assert s.get_cell("C1") == 22
    s.set_cell("B1", 0)
    s.set_cell("A1", 99)
    assert s.get_cell("C1") == 0


def test_formula_set_before_the_cell_it_uses():
    s = sheet()
    s.set_cell("B1", "=A1+1")
    s.set_cell("A1", 41)
    assert s.get_cell("B1") == 42


def test_replaced_formula_stops_depending():
    s = sheet()
    s.set_cell("A1", 1)
    s.set_cell("C1", 7)
    s.set_cell("B1", "=A1")
    s.set_cell("B1", "=C1")
    s.set_cell("A1", 1000)
    assert s.get_cell("B1") == 7
    s.set_cell("C1", 8)
    assert s.get_cell("B1") == 8


def test_middle_of_chain_becomes_a_formula():
    s = sheet()
    s.set_cell("A1", 1)
    s.set_cell("B1", 2)
    s.set_cell("C1", "=B1+1")
    s.set_cell("B1", "=A1+10")
    assert s.get_cell("C1") == 12
    s.set_cell("A1", 5)
    assert s.get_cell("C1") == 16


def test_cell_set_back_to_empty_like_zero():
    s = sheet()
    s.set_cell("A1", 3)
    s.set_cell("B1", "=A1+A1")
    s.set_cell("A1", 0)
    assert s.get_cell("B1") == 0


def test_one_cell_feeds_many():
    s = sheet()
    s.set_cell("A1", 1)
    for col in "BCDEFG":
        s.set_cell(f"{col}1", "=A1+1")
    s.set_cell("A1", 9)
    assert [s.get_cell(f"{c}1") for c in "BCDEFG"] == [10] * 6
