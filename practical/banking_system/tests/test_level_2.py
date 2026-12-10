"""Level 2: top_spenders."""

from common import load_practical

sol = load_practical(__file__)


def example():
    b = sol.BankingSystem()
    for i, a in enumerate(["a", "b", "c"], 1):
        b.create_account(i, a)
    b.deposit(4, "a", 100)
    b.deposit(5, "b", 100)
    b.transfer(6, "a", "b", 40)
    b.transfer(7, "b", "c", 40)
    b.transfer(8, "a", "c", 10)
    return b


def test_top_spenders():
    assert example().top_spenders(9, 2) == [("a", 50), ("b", 40)]


def test_n_larger_than_account_count_includes_zero_spenders():
    assert example().top_spenders(9, 5) == [("a", 50), ("b", 40), ("c", 0)]


def test_ties_break_by_id():
    b = sol.BankingSystem()
    for i, a in enumerate(["d", "b", "c", "a"], 1):
        b.create_account(i, a)
    b.deposit(5, "d", 10)
    b.deposit(6, "b", 10)
    b.transfer(7, "d", "a", 5)
    b.transfer(8, "b", "a", 5)
    assert b.top_spenders(9, 4) == [("b", 5), ("d", 5), ("a", 0), ("c", 0)]


def test_deposits_and_incoming_do_not_count():
    b = sol.BankingSystem()
    b.create_account(1, "rich")
    b.create_account(2, "spender")
    b.deposit(3, "rich", 1000)
    b.deposit(4, "spender", 10)
    b.transfer(5, "spender", "rich", 10)
    assert b.top_spenders(6, 2) == [("spender", 10), ("rich", 0)]


def test_failed_transfers_do_not_count():
    b = sol.BankingSystem()
    b.create_account(1, "a")
    b.create_account(2, "b")
    b.deposit(3, "a", 10)
    b.transfer(4, "a", "b", 50)
    b.transfer(5, "a", "a", 5)
    assert b.top_spenders(6, 2) == [("a", 0), ("b", 0)]


def test_totals_accumulate():
    b = sol.BankingSystem()
    b.create_account(1, "a")
    b.create_account(2, "b")
    b.deposit(3, "a", 100)
    for t in range(4, 9):
        b.transfer(t, "a", "b", 3)
    assert b.top_spenders(10, 1) == [("a", 15)]


def test_no_accounts():
    assert sol.BankingSystem().top_spenders(1, 3) == []


def test_n_zero():
    assert example().top_spenders(9, 0) == []
