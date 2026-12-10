"""Level 4: SUM ranges, and speed on long chains."""

import time

import pytest

from common import load_practical

sol = load_practical(__file__)

N = 2000


def sheet():
    return sol.Spreadsheet()


def test_sum_column_range():
    s = sheet()
    s.set_cell("A1", 1)
    s.set_cell("A2", 2)
    s.set_cell("B1", "=SUM(A1:A3) + 10")
    assert s.get_cell("B1") == 13


def test_sum_rectangle():
    s = sheet()
    values = {"A1": 1, "A2": 2, "B1": 10, "B2": 20, "C1": 100, "A3": 1000}
    for cell, v in values.items():
        s.set_cell(cell, v)
    s.set_cell("D1", "=SUM(A1:B2)")
    s.set_cell("D2", "=SUM(A1:C3)")
    assert s.get_cell("D1") == 33
    assert s.get_cell("D2") == 1133


def test_single_cell_range_and_mixed_terms():
    s = sheet()
    s.set_cell("C3", 4)
    s.set_cell("B1", 5)
    s.set_cell("E5", "= SUM(C3:C3) + B1 + 2 + SUM(A1:A2)")
    assert s.get_cell("E5") == 11


def test_change_inside_a_range_flows_through():
    s = sheet()
    s.set_cell("A1", 1)
    s.set_cell("B1", "=SUM(A1:A3) + 10")
    s.set_cell("A3", 5)
    assert s.get_cell("B1") == 16
    s.set_cell("A2", "=A1+1")
    assert s.get_cell("B1") == 18


def test_range_containing_the_cell_is_circular():
    s = sheet()
    s.set_cell("A1", 1)
    s.set_cell("A2", 2)
    with pytest.raises(ValueError):
        s.set_cell("A2", "=SUM(A1:B1)+SUM(A1:A3)")
    assert s.get_cell("A2") == 2


def test_cycle_through_a_range():
    s = sheet()
    s.set_cell("B1", "=SUM(A1:A3)")
    with pytest.raises(ValueError):
        s.set_cell("A2", "=SUM(A1:B1)")
    assert s.get_cell("A2") == 0


def long_chain():
    s = sheet()
    s.set_cell("A1", 1)
    for i in range(2, N + 1):
        s.set_cell(f"A{i}", f"=A{i - 1}+1")
    return s


def test_long_chain_is_correct():
    s = long_chain()
    assert s.get_cell(f"A{N}") == N


def test_reads_at_the_end_of_a_long_chain_are_fast():
    s = long_chain()
    start = time.perf_counter()
    for _ in range(10_000):
        s.get_cell(f"A{N}")
    assert time.perf_counter() - start < 1.0


def test_change_at_the_root_of_a_long_chain():
    s = long_chain()
    start = time.perf_counter()
    s.set_cell("A1", 10)
    assert time.perf_counter() - start < 1.0
    assert s.get_cell(f"A{N}") == N + 9


def test_cycle_detected_on_a_long_chain():
    s = long_chain()
    with pytest.raises(ValueError):
        s.set_cell("A1", f"=A{N}")
    assert s.get_cell(f"A{N}") == N


def test_change_through_stacked_diamonds():
    s = sol.Spreadsheet()
    s.set_cell("A1", 1)
    s.set_cell("B1", 1)
    for i in range(2, 31):
        s.set_cell(f"A{i}", f"=A{i-1}+B{i-1}")
        s.set_cell(f"B{i}", f"=A{i-1}+B{i-1}")
    start = time.perf_counter()
    s.set_cell("A1", 2)
    assert s.get_cell("A30") == 3 * 2**28
    assert time.perf_counter() - start < 1.0
