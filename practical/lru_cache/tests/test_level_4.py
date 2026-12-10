"""Level 4: stats, most_accessed, and memoize's .cache."""

from common import load_practical

sol = load_practical(__file__)


class Clock:
    def __init__(self):
        self.now = 0

    def __call__(self):
        return self.now


def test_hits_and_misses():
    c = sol.LRUCache(2)
    c.put("a", 1)
    c.get("a")
    c.get("a")
    c.get("z")
    assert c.stats() == {"hits": 2, "misses": 1, "evictions": 0}


def test_put_in_and_len_do_not_count():
    c = sol.LRUCache(2)
    c.put("a", 1)
    c.put("a", 2)
    "a" in c
    "z" in c
    len(c)
    assert c.stats() == {"hits": 0, "misses": 0, "evictions": 0}


def test_evictions():
    clock = Clock()
    c = sol.LRUCache(2, clock=clock)
    c.put("a", 1)
    c.put("b", 2, ttl=1)
    c.put("a", 3)                  # replacing is not an eviction
    clock.now = 5
    assert c.get("b") is None      # expired: a miss, not an eviction
    c.put("c", 3)                  # there is room again
    c.put("d", 4)                  # evicts a
    c.put("e", 5)                  # evicts c
    assert c.stats() == {"hits": 0, "misses": 1, "evictions": 2}


def test_example_from_the_level_file():
    c = sol.LRUCache(2)
    c.put("a", 1)
    c.put("b", 2)
    assert [c.get("a"), c.get("a"), c.get("b"), c.get("z")] == [1, 1, 2, None]
    assert c.most_accessed(2) == ["a", "b"]
    c.put("c", 3)
    assert c.stats() == {"hits": 3, "misses": 1, "evictions": 1}
    assert c.most_accessed(5) == ["b", "c"]


def test_most_accessed_ties_go_to_more_recent():
    c = sol.LRUCache(3)
    c.put("a", 1)
    c.put("b", 2)
    c.put("c", 3)
    c.get("b")
    c.get("a")
    assert c.most_accessed(3) == ["a", "b", "c"]
    assert c.most_accessed(1) == ["a"]


def test_put_resets_the_count_and_removal_loses_it():
    clock = Clock()
    c = sol.LRUCache(2, clock=clock)
    c.put("a", 1)
    c.get("a")
    c.get("a")
    c.put("a", 5)                  # back to 0 hits
    c.put("b", 2, ttl=10)
    c.get("b")
    assert c.most_accessed(2) == ["b", "a"]
    clock.now = 10
    assert c.most_accessed(2) == ["a"]   # b expired
    c.put("c", 3)                  # evicts a, the least recently used
    c.put("d", 4)                  # evicts b
    c.put("a", 1)                  # evicts c; a is new again, so its count starts at 0
    c.get("d")
    assert c.most_accessed(2) == ["d", "a"]


def test_memoize_exposes_its_cache():
    @sol.memoize(maxsize=2)
    def square(x):
        return x * x

    square(2)
    square(2)
    square(3)
    assert isinstance(square.cache, sol.LRUCache)
    assert len(square.cache) == 2
    assert square.cache.stats() == {"hits": 1, "misses": 2, "evictions": 0}
    square(4)
    assert square.cache.stats()["evictions"] == 1


def test_memoize_none_result_is_a_hit():
    @sol.memoize()
    def nothing(x):
        return None

    nothing(1)
    nothing(1)
    nothing(1)
    assert nothing.cache.stats() == {"hits": 2, "misses": 1, "evictions": 0}


def test_memoize_unhashable_calls_are_not_counted():
    @sol.memoize()
    def total(items):
        return sum(items)

    total([1, 2])
    total([1, 2])
    total(items=[1, 2])
    total((1, 2))
    assert total.cache.stats() == {"hits": 0, "misses": 1, "evictions": 0}
