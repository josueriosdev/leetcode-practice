"""Level 2: leases and backoff."""

from common import load_practical

sol = load_practical(__file__)


def test_level_1_constructor_still_works():
    q = sol.WorkQueue(2)
    q.add(1, "a")
    t = q.reserve(2)
    assert q.complete(1000, t) is True


def test_report_before_expiry_works():
    q = sol.WorkQueue(lease=10)
    q.add(1, "a")
    t = q.reserve(2)
    assert q.complete(11, t) is True
    assert q.status("a") == "done"


def test_report_at_exactly_expiry_is_too_late():
    q = sol.WorkQueue(lease=10)
    q.add(1, "a")
    t = q.reserve(2)
    assert q.complete(12, t) is False
    assert q.fail(13, t) is False
    assert q.status("a") == "waiting"
    assert q.task_of(q.reserve(14)) == "a"


def test_expiry_counts_as_an_attempt():
    q = sol.WorkQueue(max_attempts=2, lease=5)
    q.add(1, "a")
    q.reserve(2)                     # expires at 7
    t = q.reserve(8)                 # attempt 2, handled after the expiry
    assert t == "r2"
    assert q.complete(13, t) is False  # expired at 13: attempt 2 failed too
    assert q.status("a") == "dead"
    assert q.dead_letter() == ["a"]


def test_status_shows_the_last_timestamped_call():
    q = sol.WorkQueue(lease=5)
    q.add(1, "a")
    q.reserve(2)
    assert q.status("a") == "running"
    q.add(100, "b")
    assert q.status("a") == "waiting"


def test_expirations_handled_in_expiry_order():
    q = sol.WorkQueue(max_attempts=1, lease=10)
    q.add(1, "a")
    q.add(2, "b")
    q.reserve(3)          # a, expires 13
    q.add(4, "c")
    q.reserve(5)          # b, expires 15
    q.reserve(6)          # c, expires 16
    q.add(50, "d")
    assert q.dead_letter() == ["a", "b", "c"]


def test_backoff_doubles_after_each_failure():
    q = sol.WorkQueue(max_attempts=4, retry_delay=3)
    q.add(1, "a")
    q.fail(3, q.reserve(2))          # attempt 1: back at 3 + 3 = 6
    assert q.reserve(5) is None
    assert q.status("a") == "waiting"
    t = q.reserve(6)
    q.fail(7, t)                     # attempt 2: back at 7 + 6 = 13
    assert q.reserve(12) is None
    t = q.reserve(13)
    q.fail(14, t)                    # attempt 3: back at 14 + 12 = 26
    assert q.reserve(25) is None
    assert q.task_of(q.reserve(26)) == "a"


def test_backoff_starts_from_the_expiry_time():
    q = sol.WorkQueue(lease=10, retry_delay=5)
    q.add(1, "a")
    q.reserve(2)                     # expires at 12, back at 17
    assert q.reserve(16) is None
    assert q.task_of(q.reserve(17)) == "a"


def test_order_is_by_when_tasks_became_reservable():
    q = sol.WorkQueue(retry_delay=10)
    q.add(1, "a")
    q.fail(3, q.reserve(2))          # a back at 13
    q.add(5, "b")
    q.add(20, "c")
    # reservable from: a 13, b 5, c 20
    assert [q.task_of(q.reserve(ts)) for ts in (21, 22, 23)] == ["b", "a", "c"]


def test_ties_go_to_the_task_added_first():
    q = sol.WorkQueue(lease=4)
    q.add(1, "z")
    q.reserve(2)                     # z expires at 6, reservable again at 6
    q.add(6, "a")                    # a reservable at 6 too; z was added first
    assert q.task_of(q.reserve(7)) == "z"
    assert q.task_of(q.reserve(8)) == "a"


def test_backoff_skip_does_not_block_other_tasks():
    q = sol.WorkQueue(retry_delay=100)
    q.add(1, "a")
    q.add(2, "b")
    q.fail(4, q.reserve(3))
    assert q.task_of(q.reserve(5)) == "b"
    assert q.reserve(6) is None
