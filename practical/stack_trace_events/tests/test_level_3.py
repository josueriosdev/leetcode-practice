"""Level 3: min_samples noise filter."""

from common import load_practical

sol = load_practical(__file__)


def S(kind, ts, name):
    return (kind, ts, name)


EXAMPLE = [
    (1.0, ["main"]),
    (2.0, ["main", "a"]),
    (3.0, ["main", "b"]),
    (4.0, ["main", "b"]),
    (5.0, ["main"]),
]


def test_level_example():
    assert sol.to_events(EXAMPLE, min_samples=2) == [
        S("start", 1.0, "main"), S("start", 3.0, "b"), S("end", 5.0, "b"),
    ]


def test_start_uses_the_first_sample_of_the_run():
    samples = [(1.0, ["m"]), (2.0, ["m"]), (3.0, ["m"])]
    assert sol.to_events(samples, min_samples=3) == [S("start", 1.0, "m")]


def test_short_callee_dropped_with_finish():
    samples = [(1.0, ["m"]), (2.0, ["m", "x"]), (3.0, ["m", "x"])]
    assert sol.to_events(samples, finish=9.0, min_samples=3) == [
        S("start", 1.0, "m"), S("end", 9.0, "m"),
    ]


def test_min_samples_one_matches_level_2():
    samples = [(1.0, ["m", "a", "a"]), (2.0, ["m", "b"]), (3.0, ["m", "b", "a"]), (4.0, ["m"])]
    assert sol.to_events(samples, finish=5.0, min_samples=1) == sol.to_events(samples, finish=5.0)


def test_run_too_short_everywhere_gives_nothing():
    samples = [(1.0, ["x", "y"]), (2.0, ["z"])]
    assert sol.to_events(samples, finish=3.0, min_samples=2) == []


def test_disappearing_resets_the_count():
    samples = [(1.0, ["m", "a"]), (2.0, ["m"]), (3.0, ["m", "a"]), (4.0, ["m", "a"])]
    assert sol.to_events(samples, min_samples=2) == [S("start", 1.0, "m"), S("start", 3.0, "a")]


def test_total_count_is_not_enough_runs_must_be_consecutive():
    samples = [(1.0, ["m", "a"]), (2.0, ["m"]), (3.0, ["m", "a"]), (4.0, ["m"])]
    assert sol.to_events(samples, finish=5.0, min_samples=2) == [
        S("start", 1.0, "m"), S("end", 5.0, "m"),
    ]


def test_same_name_under_a_different_caller_is_a_new_frame():
    samples = [(1.0, ["a", "c"]), (2.0, ["b", "c"])]
    assert sol.to_events(samples, finish=3.0, min_samples=2) == []


def test_callee_is_never_shown_without_its_caller():
    samples = [(1.0, ["m"]), (2.0, ["m", "a"]), (3.0, ["m", "a"]), (4.0, ["m", "a"]), (5.0, [])]
    assert sol.to_events(samples, min_samples=3) == [
        S("start", 1.0, "m"), S("start", 2.0, "a"),
        S("end", 5.0, "a"), S("end", 5.0, "m"),
    ]


def test_output_stays_in_time_order_when_starts_are_backdated():
    samples = [
        (1.0, ["m", "a"]), (2.0, ["m", "a"]), (3.0, ["m"]),
        (4.0, ["m", "b"]), (5.0, ["m", "b"]), (6.0, ["m", "b"]), (7.0, ["m"]),
    ]
    assert sol.to_events(samples, finish=8.0, min_samples=2) == [
        S("start", 1.0, "m"), S("start", 1.0, "a"), S("end", 3.0, "a"),
        S("start", 4.0, "b"), S("end", 7.0, "b"), S("end", 8.0, "m"),
    ]
