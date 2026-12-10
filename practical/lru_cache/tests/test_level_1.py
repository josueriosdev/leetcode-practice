"""Level 1: LRUCache basics."""

import time

import pytest

from common import load_practical

sol = load_practical(__file__)


def test_put_then_get():
    c = sol.LRUCache(2)
    c.put("a", 1)
    assert c.get("a") == 1
    assert c.get("missing") is None


def test_evicts_least_recently_used():
    c = sol.LRUCache(2)
    c.put("a", 1)
    c.put("b", 2)
    c.put("c", 3)
    assert c.get("a") is None
    assert (c.get("b"), c.get("c")) == (2, 3)


def test_get_counts_as_use():
    c = sol.LRUCache(2)
    c.put("a", 1)
    c.put("b", 2)
    c.get("a")
    c.put("c", 3)
    assert c.get("b") is None
    assert c.get("a") == 1


def test_put_on_existing_key_replaces_and_counts_as_use():
    c = sol.LRUCache(2)
    c.put("a", 1)
    c.put("b", 2)
    c.put("a", 10)
    c.put("c", 3)
    assert c.get("b") is None
    assert c.get("a") == 10
    assert len(c) == 2


def test_in_does_not_count_as_use():
    c = sol.LRUCache(2)
    c.put("a", 1)
    c.put("b", 2)
    assert "a" in c
    assert "z" not in c
    c.put("c", 3)
    assert "a" not in c


def test_len():
    c = sol.LRUCache(3)
    assert len(c) == 0
    for i in range(5):
        c.put(i, i)
    assert len(c) == 3


def test_capacity_one():
    c = sol.LRUCache(1)
    c.put("a", 1)
    c.put("b", 2)
    assert (c.get("a"), c.get("b"), len(c)) == (None, 2, 1)


def test_bad_capacity():
    with pytest.raises(ValueError):
        sol.LRUCache(0)
    with pytest.raises(ValueError):
        sol.LRUCache(-3)


def test_example_from_the_level_file():
    c = sol.LRUCache(2)
    c.put("a", 1)
    c.put("b", 2)
    assert c.get("a") == 1
    c.put("c", 3)
    assert c.get("b") is None
    assert "a" in c
    c.put("a", 10)
    c.put("d", 4)                 # c is least recent now
    assert c.get("c") is None
    assert (c.get("a"), c.get("d")) == (10, 4)


def test_many_operations_run_fast():
    c = sol.LRUCache(1000)
    start = time.perf_counter()
    for i in range(100_000):
        c.put(i, i)
        c.get(i - 500)
    assert len(c) == 1000
    assert c.get(0) is None
    assert c.get(50_000) is None
    assert c.get(99_999) == 99_999
    assert time.perf_counter() - start < 3, "each operation should take about the same time"


def test_replacing_a_value_when_full_does_not_evict():
    c = sol.LRUCache(2)
    c.put("a", 1)
    c.put("b", 2)
    c.put("b", 20)
    assert c.get("a") == 1
    assert c.get("b") == 20
