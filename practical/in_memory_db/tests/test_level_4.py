"""Level 4: get_when."""

from common import load_practical

sol = load_practical(__file__)


def history():
    d = sol.InMemoryDB()
    d.set(1, "a", "x", "v1")
    d.set(5, "a", "x", "v2")
    d.delete(8, "a", "x")
    return d


def test_reads_each_point_in_time():
    d = history()
    assert d.get_when(9, "a", "x", 1) == "v1"
    assert d.get_when(10, "a", "x", 3) == "v1"
    assert d.get_when(11, "a", "x", 5) == "v2"
    assert d.get_when(12, "a", "x", 7) == "v2"
    assert d.get_when(13, "a", "x", 8) is None
    assert d.get_when(14, "a", "x", 13) is None


def test_before_anything_was_written():
    d = sol.InMemoryDB()
    d.set(5, "a", "x", "v")
    assert d.get_when(6, "a", "x", 4) is None
    assert d.get_when(7, "nobody", "x", 6) is None


def test_get_when_does_not_change_the_present():
    d = history()
    d.get_when(9, "a", "x", 3)
    assert d.get(10, "a", "x") is None


def test_rewrite_after_delete():
    d = history()
    d.set(20, "a", "x", "v3")
    assert d.get_when(21, "a", "x", 10) is None
    assert d.get_when(22, "a", "x", 20) == "v3"
    assert d.get_when(23, "a", "x", 6) == "v2"


def test_expiry_counts_at_that_time():
    d = sol.InMemoryDB()
    d.set_with_ttl(10, "k", "f", "temp", 5)
    assert d.get_when(30, "k", "f", 14) == "temp"
    assert d.get_when(31, "k", "f", 15) is None
    assert d.get_when(32, "k", "f", 9) is None


def test_ttl_replaced_by_plain_set():
    d = sol.InMemoryDB()
    d.set_with_ttl(10, "k", "f", "temp", 5)
    d.set(12, "k", "f", "perm")
    assert d.get_when(20, "k", "f", 11) == "temp"
    assert d.get_when(21, "k", "f", 16) == "perm"


def test_value_that_expired_then_was_set_again():
    d = sol.InMemoryDB()
    d.set_with_ttl(1, "k", "f", "a", 2)
    d.set(10, "k", "f", "b")
    assert d.get_when(11, "k", "f", 2) == "a"
    assert d.get_when(12, "k", "f", 5) is None
    assert d.get_when(13, "k", "f", 10) == "b"


def test_compare_and_set_shows_up_in_history():
    d = sol.InMemoryDB()
    d.set(1, "k", "f", "a")
    d.compare_and_set(4, "k", "f", "a", "b")
    d.compare_and_set(6, "k", "f", "zzz", "c")
    assert d.get_when(7, "k", "f", 3) == "a"
    assert d.get_when(8, "k", "f", 4) == "b"
    assert d.get_when(9, "k", "f", 6) == "b"


def test_fields_have_separate_histories():
    d = sol.InMemoryDB()
    d.set(1, "k", "f", "1")
    d.set(2, "k", "g", "2")
    d.delete(3, "k", "f")
    assert d.get_when(4, "k", "g", 3) == "2"
    assert d.get_when(5, "k", "f", 2) == "1"


def test_ttl_compare_and_set_expires_in_history():
    d = sol.InMemoryDB()
    d.set(1, "k", "f", "a")
    d.compare_and_set_with_ttl(2, "k", "f", "a", "b", 3)
    assert d.get_when(10, "k", "f", 4) == "b"
    assert d.get_when(11, "k", "f", 5) is None
    assert d.get_when(12, "k", "f", 1) == "a"
