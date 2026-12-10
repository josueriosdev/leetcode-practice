"""Level 4: backup_user, restore_user."""

from common import load_practical

sol = load_practical(__file__)


def user_with_files():
    s = sol.CloudStorage()
    s.add_user("u", 100)
    s.add_file_by("u", "a", 10)
    s.add_file_by("u", "b", 20)
    return s


def test_backup_counts_files():
    s = user_with_files()
    assert s.backup_user("u") == 2
    assert s.backup_user("nobody") is None


def test_restore_brings_files_back_and_removes_new_ones():
    s = user_with_files()
    s.backup_user("u")
    s.delete_file("a")
    s.add_file_by("u", "c", 30)
    assert s.restore_user("u") == 2
    assert [s.get_file_size(n) for n in ("a", "b", "c")] == [10, 20, None]


def test_restore_skips_names_owned_by_someone_else():
    s = user_with_files()
    s.backup_user("u")
    s.delete_file("a")
    s.add_file("a", 5)
    s.add_file_by("u", "c", 30)
    assert s.restore_user("u") == 1
    assert [s.get_file_size(n) for n in ("a", "b", "c")] == [5, 20, None]
    assert s.add_file_by("u", "d", 80) == 0
    assert s.add_file_by("u", "e", 1) is None


def test_restore_skips_names_owned_by_another_user():
    s = user_with_files()
    s.add_user("v", 100)
    s.backup_user("u")
    s.delete_file("b")
    s.add_file_by("v", "b", 99)
    assert s.restore_user("u") == 1
    assert s.get_file_size("b") == 99


def test_restore_without_backup_empties_the_user():
    s = user_with_files()
    assert s.restore_user("u") == 0
    assert s.get_file_size("a") is None and s.get_file_size("b") is None
    assert s.add_file_by("u", "big", 100) == 0


def test_restore_missing_user():
    assert sol.CloudStorage().restore_user("nobody") is None


def test_newer_backup_replaces_older():
    s = user_with_files()
    s.backup_user("u")
    s.delete_file("a")
    assert s.backup_user("u") == 1
    s.add_file_by("u", "c", 1)
    assert s.restore_user("u") == 1
    assert [s.get_file_size(n) for n in ("a", "b", "c")] == [None, 20, None]


def test_capacity_is_tracked_after_restore():
    s = user_with_files()
    s.backup_user("u")
    s.delete_file("a")
    s.delete_file("b")
    s.restore_user("u")
    assert s.add_file_by("u", "c", 70) == 0
    assert s.add_file_by("u", "d", 1) is None


def test_backup_is_a_copy():
    s = user_with_files()
    s.backup_user("u")
    s.delete_file("b")
    s.add_file_by("u", "b", 5)
    s.restore_user("u")
    assert s.get_file_size("b") == 20


def test_merge_drops_source_backup_and_target_backup_excludes_merged_files():
    s = user_with_files()
    s.add_user("v", 50)
    s.add_file_by("v", "z", 5)
    s.backup_user("u")
    s.backup_user("v")
    s.merge_user("u", "v")
    assert s.restore_user("u") == 2
    assert s.get_file_size("z") is None
    s.add_user("v", 50)
    assert s.restore_user("v") == 0
