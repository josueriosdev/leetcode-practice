"""Level 4: choosing fixed or sliding per rule."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def limiter():
    return sol.RateLimiter({"/charge": (2, 10, "fixed"), "/refund": (1, 10, "sliding")}, default=(1, 5))


def test_example_from_the_level_file():
    lim = limiter()
    assert lim.check(1, "a", "/charge") == (True, 0)
    assert lim.check(2, "a", "/charge") == (True, 0)
    assert lim.check(3, "a", "/charge") == (False, 7)
    assert lim.check(10, "a", "/charge") == (True, 0)


def test_fixed_rule_retry_is_until_next_window():
    lim = limiter()
    lim.check(1, "a", "/charge")
    lim.check(2, "a", "/charge")
    assert lim.check(9, "a", "/charge") == (False, 1)
    assert lim.check(10, "a", "/charge") == (True, 0)
    assert lim.check(11, "a", "/charge") == (True, 0)
    assert lim.check(12, "a", "/charge") == (False, 8)


def test_fixed_rule_allows_a_burst_across_the_boundary():
    lim = limiter()
    assert [lim.check(t, "a", "/charge")[0] for t in (8, 9, 10, 11)] == [True, True, True, True]


def test_sliding_named_explicitly():
    lim = limiter()
    assert lim.check(4, "a", "/refund") == (True, 0)
    assert lim.check(10, "a", "/refund") == (False, 4)
    assert lim.check(14, "a", "/refund") == (True, 0)


def test_two_element_rules_are_still_sliding():
    lim = limiter()
    assert lim.check(1, "a", "/other") == (True, 0)
    assert lim.check(5, "a", "/other") == (False, 1)
    assert lim.check(6, "a", "/other") == (True, 0)


def test_default_can_be_fixed():
    lim = sol.RateLimiter({}, default=(1, 5, "fixed"))
    assert lim.check(4, "a", "/x") == (True, 0)
    assert lim.check(5, "a", "/x") == (True, 0)      # sliding would reject this
    assert lim.check(6, "a", "/x") == (False, 4)


def test_counts_stay_per_client_and_endpoint():
    lim = sol.RateLimiter({"/a": (1, 10, "fixed")}, default=(1, 10, "fixed"))
    assert lim.check(1, "u1", "/a") == (True, 0)
    assert lim.check(1, "u2", "/a") == (True, 0)
    assert lim.check(1, "u1", "/b") == (True, 0)
    assert lim.check(2, "u1", "/a") == (False, 8)


def test_unknown_rule_name_raises():
    with pytest.raises(ValueError):
        sol.RateLimiter({"/a": (1, 10, "leaky")}, default=(1, 10))
    with pytest.raises(ValueError):
        sol.RateLimiter({}, default=(1, 10, "token"))


def test_fixed_rejection_at_window_start_waits_a_full_window():
    lim = sol.RateLimiter({}, default=(1, 10, "fixed"))
    assert lim.check(10, "a", "/x") == (True, 0)
    assert lim.check(10, "a", "/x") == (False, 10)
