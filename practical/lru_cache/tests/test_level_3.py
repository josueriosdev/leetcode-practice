"""Level 3: the memoize decorator."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def counted(maxsize=128):
    calls = []

    @sol.memoize(maxsize=maxsize)
    def add(a, b=0):
        """Adds two numbers."""
        calls.append((a, b))
        return a + b

    return add, calls


def test_same_arguments_call_once():
    add, calls = counted()
    assert add(1, 2) == 3
    assert add(1, 2) == 3
    assert len(calls) == 1


def test_different_arguments_call_again():
    add, calls = counted()
    add(1, 2)
    add(2, 1)
    add(1)
    assert len(calls) == 3


def test_keyword_order_does_not_matter():
    add, calls = counted()
    assert add(a=1, b=2) == 3
    assert add(b=2, a=1) == 3
    assert len(calls) == 1


def test_none_results_are_remembered():
    calls = []

    @sol.memoize()
    def nothing(x):
        calls.append(x)
        return None

    assert nothing(1) is None
    assert nothing(1) is None
    assert calls == [1]


def test_exceptions_are_not_remembered():
    calls = []

    @sol.memoize()
    def flaky(x):
        calls.append(x)
        if len(calls) == 1:
            raise RuntimeError("first call fails")
        return x * 2

    with pytest.raises(RuntimeError):
        flaky(5)
    assert flaky(5) == 10
    assert flaky(5) == 10
    assert len(calls) == 2


def test_unhashable_arguments_call_through():
    calls = []

    @sol.memoize()
    def total(items):
        calls.append(1)
        return sum(items)

    assert total([1, 2, 3]) == 6
    assert total([1, 2, 3]) == 6
    assert len(calls) == 2
    assert total((1, 2, 3)) == 6
    assert total((1, 2, 3)) == 6
    assert len(calls) == 3
    assert total(items=[1, 2]) == 3
    assert total(items=[1, 2]) == 3
    assert len(calls) == 5


def test_keeps_name_and_doc():
    add, _ = counted()
    assert add.__name__ == "add"
    assert add.__doc__ == "Adds two numbers."


def test_maxsize_forgets_least_recently_used():
    add, calls = counted(maxsize=2)
    add(1)
    add(2)
    add(1)          # 1 is now the most recent
    add(3)          # forgets 2
    add(1)
    add(3)
    assert len(calls) == 3
    add(2)
    assert len(calls) == 4


def test_each_function_has_its_own_memory():
    add1, calls1 = counted()
    add2, calls2 = counted()
    add1(1, 1)
    add2(1, 1)
    assert (len(calls1), len(calls2)) == (1, 1)


def test_cache_class_still_works():
    c = sol.LRUCache(1)
    c.put("a", 1)
    assert c.get("a") == 1
