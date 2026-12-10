"""Level 3: add_user, add_file_by, merge_user."""

from common import load_practical

sol = load_practical(__file__)


def test_add_user():
    s = sol.CloudStorage()
    assert s.add_user("u1", 100) is True
    assert s.add_user("u1", 5) is False


def test_add_file_by_returns_remaining_capacity():
    s = sol.CloudStorage()
    s.add_user("u1", 100)
    assert s.add_file_by("u1", "a", 60) == 40
    assert s.add_file_by("u1", "b", 40) == 0
    assert s.get_file_size("b") == 40


def test_add_file_by_rejections_change_nothing():
    s = sol.CloudStorage()
    s.add_user("u1", 100)
    s.add_file_by("u1", "a", 60)
    assert s.add_file_by("u1", "b", 41) is None
    assert s.add_file_by("u1", "a", 1) is None
    assert s.add_file_by("nobody", "c", 1) is None
    assert s.get_file_size("b") is None and s.get_file_size("c") is None
    assert s.add_file_by("u1", "d", 40) == 0


def test_names_are_unique_across_users_and_admin():
    s = sol.CloudStorage()
    s.add_user("u1", 100)
    s.add_user("u2", 100)
    s.add_file("shared", 1)
    s.add_file_by("u1", "mine", 1)
    assert s.add_file_by("u2", "shared", 1) is None
    assert s.add_file_by("u2", "mine", 1) is None
    assert s.add_file("mine", 1) is False


def test_admin_is_not_a_user():
    s = sol.CloudStorage()
    assert s.add_file_by("admin", "a", 1) is None
    assert s.add_file("huge", 10**12) is True


def test_delete_frees_space_for_the_owner():
    s = sol.CloudStorage()
    s.add_user("u1", 100)
    s.add_file_by("u1", "a", 70)
    assert s.delete_file("a") == 70
    assert s.add_file_by("u1", "b", 100) == 0


def test_merge_user():
    s = sol.CloudStorage()
    s.add_user("u1", 100)
    s.add_file_by("u1", "a", 60)
    s.add_user("u2", 30)
    s.add_file_by("u2", "b", 10)
    assert s.merge_user("u1", "u2") == 60
    assert s.add_file_by("u2", "c", 1) is None
    assert s.delete_file("b") == 10
    assert s.add_file_by("u1", "c", 70) == 0


def test_merge_rules():
    s = sol.CloudStorage()
    s.add_user("u1", 10)
    assert s.merge_user("u1", "u1") is None
    assert s.merge_user("u1", "nobody") is None
    assert s.merge_user("nobody", "u1") is None
    assert s.add_file_by("u1", "a", 10) == 0


def test_removed_user_can_be_added_again():
    s = sol.CloudStorage()
    s.add_user("u1", 50)
    s.add_user("u2", 50)
    s.add_file_by("u2", "b", 10)
    s.merge_user("u1", "u2")
    assert s.add_user("u2", 5) is True
    assert s.add_file_by("u2", "c", 5) == 0
    assert s.get_file_size("b") == 10


def test_largest_still_covers_everyone():
    s = sol.CloudStorage()
    s.add_user("u1", 100)
    s.add_file("x1", 5)
    s.add_file_by("u1", "x2", 50)
    assert s.get_n_largest("x", 5) == [("x2", 50), ("x1", 5)]


def test_user_named_admin_is_an_ordinary_user():
    s = sol.CloudStorage()
    s.add_file("x", 5)
    assert s.add_file_by("admin", "y", 1) is None
    assert s.add_user("admin", 10) is True
    assert s.add_file_by("admin", "y", 10) == 0
    assert s.delete_file("x") == 5
