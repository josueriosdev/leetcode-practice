"""Level 4: validation and update_rate."""

import math

import pytest

from common import load_practical

sol = load_practical(__file__)

BAD = [
    "USD:EUR",
    "USD:EUR:0.9:1",
    "USD::0.9",
    ":EUR:0.9",
    "USD:EUR:abc",
    "USD:EUR:0",
    "USD:EUR:-2",
    "USD:EUR:nan",
    "USD:EUR:inf",
    "USD:USD:1",
    "USD:EUR:0.9,,EUR:GBP:0.8",
    "USD:EUR:0.9,",
    "USD:EUR:",
    "USD:EUR:0.9, ,EUR:GBP:0.8",
    "USD:EUR:0.9,EUR:USD:1.1",
    "USD:EUR:0.9,USD:EUR:0.8",
]


@pytest.mark.parametrize("rates", BAD)
def test_malformed_input_raises(rates):
    with pytest.raises(ValueError):
        sol.CurrencyConverter(rates)


def test_valid_input_still_accepted():
    assert sol.CurrencyConverter(" ").get_rate("A", "B") is None
    assert sol.CurrencyConverter("A:B:1e3").get_rate("A", "B") == pytest.approx(1000)


def test_update_replaces_either_direction():
    c = sol.CurrencyConverter("USD:EUR:0.9")
    c.update_rate("EUR", "USD", 1.25)
    assert c.get_rate("USD", "EUR") == pytest.approx(0.8)
    c.update_rate("USD", "EUR", 0.5)
    assert c.get_rate("EUR", "USD") == pytest.approx(2)


def test_update_adds_new_currencies():
    c = sol.CurrencyConverter("USD:EUR:0.9")
    c.update_rate("EUR", "GBP", 0.5)
    assert c.get_rate("USD", "GBP") == pytest.approx(0.45)
    c2 = sol.CurrencyConverter("")
    c2.update_rate("A", "B", 4)
    assert c2.get_rate("B", "A") == pytest.approx(0.25)


def test_update_changes_best_rate():
    c = sol.CurrencyConverter("USD:EUR:0.9,USD:GBP:0.75,GBP:EUR:1.25")
    c.update_rate("USD", "EUR", 1.0)
    result = c.best_rate("USD", "EUR")
    assert result[0] == pytest.approx(1.0)
    assert list(result[1]) == ["USD", "EUR"]


@pytest.mark.parametrize("args", [("USD", "USD", 1), ("", "EUR", 1), ("USD", "", 1),
                                  ("USD", "EUR", 0), ("USD", "EUR", -1), ("USD", "EUR", math.inf),
                                  ("USD", "EUR", math.nan)])
def test_bad_update_raises_and_changes_nothing(args):
    c = sol.CurrencyConverter("USD:EUR:0.9")
    with pytest.raises(ValueError):
        c.update_rate(*args)
    assert c.get_rate("USD", "EUR") == pytest.approx(0.9)
    assert c.get_rate("USD", "GBP") is None
