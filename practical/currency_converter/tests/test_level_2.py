"""Level 2: rates through chains of conversions."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def conv(rates="USD:EUR:0.9,EUR:GBP:0.8,JPY:KRW:9.5"):
    return sol.CurrencyConverter(rates)


def test_two_steps():
    assert conv().get_rate("USD", "GBP") == pytest.approx(0.72)


def test_two_steps_backwards():
    assert conv().get_rate("GBP", "USD") == pytest.approx(1 / 0.72)


def test_not_connected():
    c = conv()
    assert c.get_rate("USD", "KRW") is None
    assert c.get_rate("KRW", "GBP") is None


def test_other_group_still_works():
    assert conv().get_rate("KRW", "JPY") == pytest.approx(1 / 9.5)


def test_long_chain():
    rates = ",".join(f"C{i}:C{i + 1}:2" for i in range(20))
    c = conv(rates)
    assert c.get_rate("C0", "C20") == pytest.approx(2 ** 20)
    assert c.get_rate("C20", "C0") == pytest.approx(2 ** -20)
    assert c.get_rate("C5", "C8") == pytest.approx(8)


def test_chain_that_needs_both_directions():
    c = conv("A:B:2,C:B:4")      # A -> B forward, then B -> C backward
    assert c.get_rate("A", "C") == pytest.approx(0.5)
    assert c.get_rate("C", "A") == pytest.approx(2)


def test_rates_with_a_loop():
    c = conv("A:B:2,B:C:3,C:A:" + str(1 / 6) + ",C:D:10")
    assert c.get_rate("A", "D") == pytest.approx(60)
    assert c.get_rate("D", "B") == pytest.approx(1 / 30)


def test_branching():
    c = conv("H:A:2,H:B:3,A:A2:5,B:B2:7")
    assert c.get_rate("A2", "B2") == pytest.approx(21 / 10)


def test_direct_rates_unchanged():
    assert conv().get_rate("USD", "EUR") == pytest.approx(0.9)
    assert conv().get_rate("USD", "USD") == pytest.approx(1.0)
