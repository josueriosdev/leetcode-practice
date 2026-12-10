"""Level 4: merge_accounts, get_balance."""

from common import load_practical

sol = load_practical(__file__)


def two(a_amount=50, b_amount=20):
    b = sol.BankingSystem()
    b.create_account(1, "a")
    b.create_account(2, "b")
    b.deposit(3, "a", a_amount)
    b.deposit(4, "b", b_amount)
    return b


def test_merge_combines_balances():
    b = two()
    assert b.merge_accounts(5, "a", "b") is True
    assert b.deposit(6, "a", 1) == 71


def test_merged_account_is_gone():
    b = two()
    b.merge_accounts(5, "a", "b")
    assert b.deposit(6, "b", 1) is None
    assert b.transfer(7, "a", "b", 1) is None
    assert b.top_spenders(8, 5) == [("a", 0)]


def test_merge_rules():
    b = two()
    assert b.merge_accounts(5, "a", "a") is False
    assert b.merge_accounts(6, "a", "zzz") is False
    assert b.merge_accounts(7, "zzz", "a") is False
    assert b.deposit(8, "a", 1) == 51


def test_merge_combines_spending():
    b = sol.BankingSystem()
    for i, a in enumerate(["a", "b", "c"], 1):
        b.create_account(i, a)
    b.deposit(4, "a", 100)
    b.deposit(5, "b", 100)
    b.transfer(6, "a", "c", 10)
    b.transfer(7, "b", "c", 30)
    b.merge_accounts(8, "a", "b")
    assert b.top_spenders(9, 2) == [("a", 40), ("c", 0)]


def test_pending_payments_move_to_account_1():
    b = two()
    pid = b.schedule_payment(5, "b", 15, 10)
    b.merge_accounts(6, "a", "b")
    assert b.cancel_payment(7, "b", pid) is False
    assert b.deposit(20, "a", 1) == 56


def test_moved_payment_can_be_cancelled_through_account_1():
    b = two()
    pid = b.schedule_payment(5, "b", 15, 10)
    b.merge_accounts(6, "a", "b")
    assert b.cancel_payment(7, "a", pid) is True
    assert b.deposit(20, "a", 1) == 71


def test_get_balance_in_the_past():
    b = two()
    b.merge_accounts(5, "a", "b")
    assert b.get_balance(7, "a", 6) == 70
    assert b.get_balance(8, "a", 5) == 70
    assert b.get_balance(9, "a", 4) == 50
    assert b.get_balance(10, "a", 2) == 0


def test_get_balance_before_account_existed():
    b = two()
    assert b.get_balance(5, "b", 1) is None
    assert b.get_balance(6, "zzz", 5) is None


def test_merged_away_account_history():
    b = two()
    b.merge_accounts(5, "a", "b")
    assert b.get_balance(6, "b", 4) == 20
    assert b.get_balance(7, "b", 5) is None
    assert b.get_balance(8, "b", 7) is None


def test_get_balance_sees_payments_at_their_due_time():
    b = two()
    b.schedule_payment(5, "a", 30, 3)
    assert b.get_balance(20, "a", 7) == 50
    assert b.get_balance(21, "a", 8) == 20


def test_recreated_account_starts_empty():
    b = two()
    b.merge_accounts(5, "a", "b")
    assert b.create_account(6, "b") is True
    assert b.deposit(7, "b", 3) == 3
    assert b.get_balance(8, "b", 4) == 20
    assert b.get_balance(9, "b", 5) is None
    assert b.get_balance(10, "b", 7) == 3
    assert b.top_spenders(11, 2) == [("a", 0), ("b", 0)]


def test_get_balance_sees_incoming_transfer():
    b = two()
    b.transfer(5, "a", "b", 10)
    assert b.get_balance(6, "b", 5) == 30
    assert b.get_balance(7, "b", 4) == 20
