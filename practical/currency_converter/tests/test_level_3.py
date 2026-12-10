"""Level 3: best_rate over paths that do not repeat a currency."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def conv(rates="USD:EUR:0.9,USD:GBP:0.75,GBP:EUR:1.25"):
    return sol.CurrencyConverter(rates)


def check(result, rate, path):
    assert result is not None
    got_rate, got_path = result
    assert got_rate == pytest.approx(rate)
    assert list(got_path) == path


def test_indirect_beats_direct():
    check(conv().best_rate("USD", "EUR"), 0.9375, ["USD", "GBP", "EUR"])


def test_direct_beats_indirect():
    check(conv().best_rate("EUR", "USD"), 1 / 0.9, ["EUR", "USD"])


def test_same_currency():
    check(conv().best_rate("USD", "USD"), 1.0, ["USD"])


def test_missing():
    c = conv()
    assert c.best_rate("USD", "JPY") is None
    assert c.best_rate("JPY", "JPY") is None
    assert conv("A:B:2,C:D:3").best_rate("A", "D") is None


def test_only_path():
    check(conv("A:B:2,B:C:3").best_rate("C", "A"), 1 / 6, ["C", "B", "A"])


def test_longer_path_wins():
    rates = "A:B:1,B:C:1,C:D:1,D:E:10,A:E:5"
    check(conv(rates).best_rate("A", "E"), 10, ["A", "B", "C", "D", "E"])


def test_loops_do_not_count():
    # A -> B -> C -> A returns more than you start with. Paths cannot repeat a
    # currency, so that loop cannot be used to inflate the answer.
    rates = "A:B:2,B:C:2,C:A:2,C:D:1"
    check(conv(rates).best_rate("A", "D"), 4, ["A", "B", "C", "D"])


def test_best_path_uses_a_rate_backwards():
    # A -> C -> B -> D uses B:C backwards (1 / 1) and beats every other path.
    rates = "A:B:2,B:D:3,A:C:4,C:D:1,A:D:5,B:C:1"
    check(conv(rates).best_rate("A", "D"), 12, ["A", "C", "B", "D"])


def test_get_rate_still_works():
    assert conv("USD:EUR:0.9,EUR:GBP:0.8").get_rate("USD", "GBP") == pytest.approx(0.72)
