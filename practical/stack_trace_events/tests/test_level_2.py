"""Level 2: repeated names, identical samples, finish."""

from common import load_practical

sol = load_practical(__file__)


def S(kind, ts, name):
    return (kind, ts, name)


def test_level_example_repeated_names():
    samples = [(1.0, ["main", "a", "b", "a"]), (2.0, ["main", "a", "a"])]
    assert sol.to_events(samples) == [
        S("start", 1.0, "main"), S("start", 1.0, "a"), S("start", 1.0, "b"), S("start", 1.0, "a"),
        S("end", 2.0, "a"), S("end", 2.0, "b"), S("start", 2.0, "a"),
    ]


def test_recursion_getting_deeper_only_starts_the_new_frame():
    samples = [(1.0, ["walk"]), (2.0, ["walk", "walk"]), (3.0, ["walk", "walk", "walk"])]
    assert sol.to_events(samples) == [
        S("start", 1.0, "walk"), S("start", 2.0, "walk"), S("start", 3.0, "walk"),
    ]


def test_recursion_unwinding_ends_innermost_first():
    samples = [(1.0, ["walk", "walk", "walk"]), (2.0, ["walk"])]
    assert sol.to_events(samples) == [
        S("start", 1.0, "walk"), S("start", 1.0, "walk"), S("start", 1.0, "walk"),
        S("end", 2.0, "walk"), S("end", 2.0, "walk"),
    ]


def test_same_names_in_a_different_order_are_different_frames():
    samples = [(1.0, ["a", "b"]), (2.0, ["b", "a"])]
    assert sol.to_events(samples) == [
        S("start", 1.0, "a"), S("start", 1.0, "b"),
        S("end", 2.0, "b"), S("end", 2.0, "a"),
        S("start", 2.0, "b"), S("start", 2.0, "a"),
    ]


def test_identical_samples_produce_nothing():
    samples = [(1.0, ["main", "a"]), (2.0, ["main", "a"]), (3.0, ["main", "a"])]
    assert sol.to_events(samples) == [S("start", 1.0, "main"), S("start", 1.0, "a")]


def test_finish_ends_open_frames_innermost_first():
    assert sol.to_events([(1.0, ["main", "a"])], finish=4.0) == [
        S("start", 1.0, "main"), S("start", 1.0, "a"),
        S("end", 4.0, "a"), S("end", 4.0, "main"),
    ]


def test_finish_with_nothing_running():
    assert sol.to_events([(1.0, ["main"]), (2.0, [])], finish=3.0) == [
        S("start", 1.0, "main"), S("end", 2.0, "main"),
    ]


def test_finish_none_is_the_level_1_behavior():
    samples = [(1.0, ["m", "r", "r"]), (2.0, ["m", "r"])]
    assert sol.to_events(samples, finish=None) == sol.to_events(samples)


def test_finish_on_no_samples():
    assert sol.to_events([], finish=5.0) == []


def test_every_start_has_a_matching_end_after_finish():
    samples = [(1.0, ["m", "a", "a"]), (2.0, ["m", "b"]), (3.0, ["m", "b", "a", "b"]), (4.0, ["m"])]
    events = sol.to_events(samples, finish=5.0)
    depth = 0
    for kind, _, _ in events:
        depth += 1 if kind == "start" else -1
        assert depth >= 0
    assert depth == 0
    assert [e for e in events if e[0] == "end"][-1] == S("end", 5.0, "m")


def test_finish_at_time_zero_still_ends_frames():
    assert sol.to_events([(0.0, ["m"])], finish=0.0) == [("start", 0.0, "m"), ("end", 0.0, "m")]
