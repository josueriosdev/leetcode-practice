"""Level 2: expiry with an injected clock."""

import pytest

from common import load_practical

sol = load_practical(__file__)


class Clock:
    def __init__(self):
        self.now = 0

    def __call__(self):
        return self.now


def make(capacity=2):
    clock = Clock()
    return sol.LRUCache(capacity, clock=clock), clock


def test_entry_expires_after_ttl():
    c, clock = make()
    c.put("token", "abc", ttl=5)
    clock.now = 4.9
    assert c.get("token") == "abc"
    clock.now = 5
    assert c.get("token") is None


def test_no_ttl_never_expires():
    c, clock = make()
    c.put("a", 1)
    clock.now = 10**9
    assert c.get("a") == 1


def test_plain_put_clears_ttl():
    c, clock = make()
    clock.now = 6
    c.put("k", 1, ttl=1)
    c.put("k", 2)
    clock.now = 100
    assert c.get("k") == 2


def test_new_ttl_counts_from_the_new_put():
    c, clock = make()
    c.put("k", 1, ttl=10)
    clock.now = 8
    c.put("k", 2, ttl=3)
    clock.now = 10.5
    assert c.get("k") == 2
    clock.now = 11
    assert c.get("k") is None


def test_get_removes_expired_entry():
    c, clock = make()
    c.put("a", 1, ttl=5)
    c.put("b", 2)
    clock.now = 5
    assert len(c) == 2            # nobody has looked yet
    assert c.get("a") is None
    assert len(c) == 1


def test_in_is_false_for_expired():
    c, clock = make()
    c.put("a", 1, ttl=2)
    assert "a" in c
    clock.now = 2
    assert "a" not in c


def test_least_recently_used_goes_even_if_another_entry_expired():
    c, clock = make()
    c.put("a", 1)
    c.put("b", 2, ttl=1)
    clock.now = 5
    c.put("c", 3)
    assert "a" not in c
    assert c.get("b") is None
    assert c.get("c") == 3


def test_bad_ttl():
    c, _ = make()
    with pytest.raises(ValueError):
        c.put("a", 1, ttl=0)
    with pytest.raises(ValueError):
        c.put("a", 1, ttl=-1)


def test_default_clock():
    c = sol.LRUCache(2)
    c.put("a", 1)
    c.put("b", 2, ttl=3600)
    assert (c.get("a"), c.get("b")) == (1, 2)


def test_lru_order_still_applies_to_entries_with_ttl():
    c, clock = make()
    c.put("a", 1, ttl=100)
    c.put("b", 2, ttl=100)
    c.get("a")
    c.put("c", 3)
    assert "b" not in c
    assert c.get("a") == 1
