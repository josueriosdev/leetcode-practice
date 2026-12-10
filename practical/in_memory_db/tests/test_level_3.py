"""Level 3: expiry."""

from common import load_practical

sol = load_practical(__file__)


def db():
    return sol.InMemoryDB()


def test_field_lives_for_ttl_units():
    d = db()
    d.set_with_ttl(10, "s", "token", "abc", 5)
    assert d.get(11, "s", "token") == "abc"
    assert d.get(14, "s", "token") == "abc"
    assert d.get(15, "s", "token") is None


def test_plain_set_removes_the_expiry():
    d = db()
    d.set_with_ttl(20, "s", "token", "xyz", 10)
    d.set(21, "s", "token", "forever")
    assert d.get(100, "s", "token") == "forever"


def test_set_with_ttl_replaces_expiry():
    d = db()
    d.set_with_ttl(1, "k", "f", "a", 100)
    d.set_with_ttl(2, "k", "f", "b", 3)
    assert d.get(4, "k", "f") == "b"
    assert d.get(5, "k", "f") is None


def test_scans_skip_expired_fields():
    d = db()
    d.set(1, "k", "a", "1")
    d.set_with_ttl(2, "k", "b", "2", 3)
    d.set_with_ttl(3, "k", "bc", "3", 10)
    assert d.scan(4, "k") == [("a", "1"), ("b", "2"), ("bc", "3")]
    assert d.scan(5, "k") == [("a", "1"), ("bc", "3")]
    assert d.scan_by_prefix(6, "k", "b") == [("bc", "3")]
    assert d.scan(13, "k") == [("a", "1")]


def test_delete_expired_returns_false():
    d = db()
    d.set_with_ttl(1, "k", "f", "v", 2)
    assert d.delete(3, "k", "f") is False


def test_delete_before_expiry():
    d = db()
    d.set_with_ttl(1, "k", "f", "v", 10)
    assert d.delete(2, "k", "f") is True
    assert d.get(3, "k", "f") is None


def test_compare_and_set_does_not_see_expired_value():
    d = db()
    d.set_with_ttl(1, "k", "f", "v", 2)
    assert d.compare_and_set(3, "k", "f", "v", "w") is False
    assert d.get(4, "k", "f") is None


def test_compare_and_set_clears_expiry():
    d = db()
    d.set_with_ttl(1, "k", "f", "v", 5)
    assert d.compare_and_set(2, "k", "f", "v", "w") is True
    assert d.get(50, "k", "f") == "w"


def test_compare_and_set_with_ttl():
    d = db()
    d.set(1, "k", "f", "v")
    assert d.compare_and_set_with_ttl(2, "k", "f", "nope", "w", 5) is False
    assert d.compare_and_set_with_ttl(3, "k", "f", "v", "w", 5) is True
    assert d.get(7, "k", "f") == "w"
    assert d.get(8, "k", "f") is None


def test_compare_and_set_with_ttl_on_expired_field():
    d = db()
    d.set_with_ttl(1, "k", "f", "v", 2)
    assert d.compare_and_set_with_ttl(5, "k", "f", "v", "w", 10) is False


def test_set_after_expiry():
    d = db()
    d.set_with_ttl(1, "k", "f", "old", 2)
    d.set(5, "k", "f", "new")
    assert d.get(6, "k", "f") == "new"
