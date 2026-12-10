"""Level 1: create_account, deposit, transfer."""

from common import load_practical

sol = load_practical(__file__)


def bank(*ids):
    b = sol.BankingSystem()
    for i, account_id in enumerate(ids, 1):
        b.create_account(i, account_id)
    return b


def test_create_account():
    b = sol.BankingSystem()
    assert b.create_account(1, "a") is True
    assert b.create_account(2, "b") is True


def test_create_duplicate_account():
    b = sol.BankingSystem()
    b.create_account(1, "a")
    assert b.create_account(2, "a") is False


def test_deposit_returns_new_balance():
    b = bank("a")
    assert b.deposit(10, "a", 100) == 100
    assert b.deposit(11, "a", 25) == 125


def test_deposit_missing_account():
    assert bank("a").deposit(10, "zzz", 5) is None


def test_transfer_moves_money():
    b = bank("a", "b")
    b.deposit(10, "a", 100)
    assert b.transfer(11, "a", "b", 30) == 70
    assert b.deposit(12, "b", 5) == 35
    assert b.deposit(13, "a", 1) == 71


def test_transfer_exact_balance():
    b = bank("a", "b")
    b.deposit(10, "a", 40)
    assert b.transfer(11, "a", "b", 40) == 0


def test_transfer_insufficient_funds_changes_nothing():
    b = bank("a", "b")
    b.deposit(10, "a", 100)
    assert b.transfer(11, "a", "b", 101) is None
    assert b.deposit(12, "a", 1) == 101
    assert b.deposit(13, "b", 1) == 1


def test_transfer_missing_accounts():
    b = bank("a")
    b.deposit(10, "a", 100)
    assert b.transfer(11, "a", "zzz", 10) is None
    assert b.transfer(12, "zzz", "a", 10) is None
    assert b.deposit(13, "a", 1) == 101


def test_transfer_to_same_account():
    b = bank("a")
    b.deposit(10, "a", 100)
    assert b.transfer(11, "a", "a", 10) is None
    assert b.deposit(12, "a", 1) == 101


def test_accounts_are_independent():
    b = bank("a", "b")
    b.deposit(10, "a", 5)
    assert b.deposit(11, "b", 7) == 7
