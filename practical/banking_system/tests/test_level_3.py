"""Level 3: schedule_payment, cancel_payment."""

from common import load_practical

sol = load_practical(__file__)


def funded(amount=100):
    b = sol.BankingSystem()
    b.create_account(1, "a")
    b.create_account(2, "b")
    b.deposit(3, "a", amount)
    return b


def test_ids_are_numbered_across_the_bank():
    b = funded()
    assert b.schedule_payment(4, "a", 1, 10) == "payment1"
    assert b.schedule_payment(5, "b", 1, 10) == "payment2"
    assert b.schedule_payment(6, "a", 1, 10) == "payment3"


def test_schedule_on_missing_account():
    b = funded()
    assert b.schedule_payment(4, "zzz", 1, 10) is None
    assert b.schedule_payment(5, "a", 1, 10) == "payment1"


def test_payment_runs_at_due_time():
    b = funded()
    b.schedule_payment(4, "a", 30, 5)
    assert b.deposit(8, "a", 1) == 101
    assert b.deposit(9, "a", 1) == 72


def test_payment_runs_even_if_nothing_happens_at_due_time():
    b = funded()
    b.schedule_payment(4, "a", 30, 2)
    assert b.deposit(50, "a", 1) == 71


def test_payment_runs_before_other_calls_at_same_time():
    b = funded()
    b.schedule_payment(4, "a", 60, 6)
    assert b.transfer(10, "a", "b", 50) is None
    assert b.deposit(11, "a", 1) == 41


def test_skipped_when_funds_are_short_and_never_retried():
    b = funded(10)
    b.schedule_payment(4, "a", 50, 1)
    b.deposit(6, "a", 100)
    assert b.deposit(7, "a", 1) == 111
    assert b.top_spenders(8, 1) == [("a", 0)]


def test_same_due_time_runs_in_schedule_order():
    b = funded(100)
    b.schedule_payment(4, "a", 70, 6)
    b.schedule_payment(5, "a", 50, 5)
    assert b.deposit(20, "a", 1) == 31


def test_earlier_due_time_runs_first():
    b = funded(100)
    b.schedule_payment(4, "a", 70, 10)
    b.schedule_payment(5, "a", 50, 2)
    assert b.deposit(20, "a", 1) == 51


def test_cancel_payment():
    b = funded()
    pid = b.schedule_payment(4, "a", 30, 5)
    assert b.cancel_payment(5, "a", pid) is True
    assert b.cancel_payment(6, "a", pid) is False
    assert b.deposit(20, "a", 1) == 101


def test_cancel_rules():
    b = funded()
    pid = b.schedule_payment(4, "a", 30, 5)
    assert b.cancel_payment(5, "b", pid) is False
    assert b.cancel_payment(6, "zzz", pid) is False
    assert b.cancel_payment(7, "a", "payment99") is False
    assert b.cancel_payment(9, "a", pid) is False
    assert b.deposit(10, "a", 1) == 71


def test_successful_payments_count_as_spending():
    b = funded()
    b.transfer(4, "a", "b", 5)
    b.schedule_payment(5, "a", 20, 1)
    assert b.top_spenders(7, 2) == [("a", 25), ("b", 0)]


def test_cannot_cancel_a_skipped_payment():
    b = funded(10)
    pid = b.schedule_payment(4, "a", 50, 1)
    assert b.cancel_payment(6, "a", pid) is False


def test_payment_of_exact_balance_runs():
    b = funded(30)
    b.schedule_payment(4, "a", 30, 1)
    assert b.deposit(6, "a", 1) == 1
