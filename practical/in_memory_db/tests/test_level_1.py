"""Level 1: set, get, delete, compare_and_set."""

from common import load_practical

sol = load_practical(__file__)


def db():
    return sol.InMemoryDB()


def test_set_then_get():
    d = db()
    d.set(1, "user1", "name", "ana")
    assert d.get(2, "user1", "name") == "ana"


def test_get_missing_key_and_missing_field():
    d = db()
    assert d.get(1, "nobody", "name") is None
    d.set(2, "user1", "name", "ana")
    assert d.get(3, "user1", "age") is None


def test_set_overwrites():
    d = db()
    d.set(1, "k", "f", "old")
    d.set(2, "k", "f", "new")
    assert d.get(3, "k", "f") == "new"


def test_records_and_fields_are_independent():
    d = db()
    d.set(1, "a", "f", "1")
    d.set(2, "b", "f", "2")
    d.set(3, "a", "g", "3")
    assert (d.get(4, "a", "f"), d.get(5, "b", "f"), d.get(6, "a", "g")) == ("1", "2", "3")


def test_empty_string_is_a_real_value():
    d = db()
    d.set(1, "k", "f", "")
    assert d.get(2, "k", "f") == ""


def test_delete():
    d = db()
    d.set(1, "k", "f", "v")
    assert d.delete(2, "k", "f") is True
    assert d.get(3, "k", "f") is None
    assert d.delete(4, "k", "f") is False
    assert d.delete(5, "nobody", "f") is False


def test_delete_missing_field_of_existing_record():
    d = db()
    d.set(1, "k", "f", "v")
    assert d.delete(2, "k", "g") is False
    assert d.get(3, "k", "f") == "v"


def test_delete_only_removes_that_field():
    d = db()
    d.set(1, "k", "f", "v")
    d.set(2, "k", "g", "w")
    d.delete(3, "k", "f")
    assert d.get(4, "k", "g") == "w"


def test_compare_and_set():
    d = db()
    d.set(1, "user1", "name", "ana")
    assert d.compare_and_set(2, "user1", "name", "bob", "cy") is False
    assert d.get(3, "user1", "name") == "ana"
    assert d.compare_and_set(4, "user1", "name", "ana", "cy") is True
    assert d.get(5, "user1", "name") == "cy"


def test_compare_and_set_to_the_same_value():
    d = db()
    d.set(1, "k", "f", "v")
    assert d.compare_and_set(2, "k", "f", "v", "v") is True
    assert d.get(3, "k", "f") == "v"


def test_compare_and_set_never_creates_a_field():
    d = db()
    assert d.compare_and_set(1, "k", "f", "", "v") is False
    assert d.get(2, "k", "f") is None
    d.set(3, "k", "other", "x")
    assert d.compare_and_set(4, "k", "f", "", "v") is False
    assert d.get(5, "k", "f") is None


def test_set_after_delete():
    d = db()
    d.set(1, "k", "f", "a")
    d.delete(2, "k", "f")
    d.set(3, "k", "f", "b")
    assert d.get(4, "k", "f") == "b"
