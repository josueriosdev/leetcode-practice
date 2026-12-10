"""Level 1: parsing and direct rates."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def conv(rates="USD:EUR:0.9, EUR:GBP:0.8"):
    return sol.CurrencyConverter(rates)


def test_direct_rate():
    assert conv().get_rate("USD", "EUR") == pytest.approx(0.9)
    assert conv().get_rate("EUR", "GBP") == pytest.approx(0.8)


def test_reverse_direction():
    assert conv().get_rate("EUR", "USD") == pytest.approx(1 / 0.9)
    assert conv().get_rate("GBP", "EUR") == pytest.approx(1.25)


def test_same_currency():
    assert conv().get_rate("EUR", "EUR") == pytest.approx(1.0)
    assert conv().get_rate("GBP", "GBP") == pytest.approx(1.0)


def test_unknown_currency():
    c = conv()
    assert c.get_rate("USD", "JPY") is None
    assert c.get_rate("JPY", "USD") is None
    assert c.get_rate("JPY", "JPY") is None


def test_spaces_are_ignored():
    c = conv("  USD : EUR : 0.9 ,EUR:GBP:0.8  ")
    assert c.get_rate("USD", "EUR") == pytest.approx(0.9)
    assert c.get_rate("GBP", "EUR") == pytest.approx(1.25)


def test_codes_are_exact():
    c = conv("usd:EUR:0.9")
    assert c.get_rate("usd", "EUR") == pytest.approx(0.9)
    assert c.get_rate("USD", "EUR") is None


def test_empty_input():
    assert conv("").get_rate("USD", "EUR") is None
    assert conv("   ").get_rate("USD", "USD") is None


def test_single_rate_and_large_values():
    c = conv("USD:JPY:150.25")
    assert c.get_rate("USD", "JPY") == pytest.approx(150.25)
    assert c.get_rate("JPY", "USD") == pytest.approx(1 / 150.25)


def test_integer_rates():
    assert conv("A:B:2").get_rate("B", "A") == pytest.approx(0.5)
