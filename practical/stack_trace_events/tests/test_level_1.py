"""Level 1: to_events with unique names per stack."""

from common import load_practical

sol = load_practical(__file__)


def S(kind, ts, name):
    return (kind, ts, name)


def test_report_example():
    samples = [(1.0, ["main"]), (2.5, ["main", "func1"]), (3.1, ["main"])]
    assert sol.to_events(samples) == [
        S("start", 1.0, "main"),
        S("start", 2.5, "func1"),
        S("end", 3.1, "func1"),
    ]


def test_no_samples():
    assert sol.to_events([]) == []


def test_single_sample_starts_everything_outermost_first():
    assert sol.to_events([(0.5, ["main", "a", "b"])]) == [
        S("start", 0.5, "main"), S("start", 0.5, "a"), S("start", 0.5, "b"),
    ]


def test_frames_in_the_last_sample_never_end():
    events = sol.to_events([(1.0, ["main"]), (2.0, ["main", "a"])])
    assert all(kind == "start" for kind, _, _ in events)


def test_sibling_switch_ends_before_starts():
    assert sol.to_events([(1.0, ["main", "a"]), (2.0, ["main", "b", "c"])]) == [
        S("start", 1.0, "main"), S("start", 1.0, "a"),
        S("end", 2.0, "a"), S("start", 2.0, "b"), S("start", 2.0, "c"),
    ]


def test_several_frames_end_innermost_first():
    assert sol.to_events([(1.0, ["main", "a", "b", "c"]), (2.0, ["main"])]) == [
        S("start", 1.0, "main"), S("start", 1.0, "a"), S("start", 1.0, "b"), S("start", 1.0, "c"),
        S("end", 2.0, "c"), S("end", 2.0, "b"), S("end", 2.0, "a"),
    ]


def test_empty_stack_ends_everything():
    assert sol.to_events([(1.0, ["main", "a"]), (2.0, []), (3.0, ["main"])]) == [
        S("start", 1.0, "main"), S("start", 1.0, "a"),
        S("end", 2.0, "a"), S("end", 2.0, "main"),
        S("start", 3.0, "main"),
    ]


def test_starting_from_an_empty_stack():
    assert sol.to_events([(1.0, []), (2.0, ["main"])]) == [S("start", 2.0, "main")]


def test_a_function_that_returns_and_is_called_again_is_two_calls():
    samples = [(1.0, ["main", "a"]), (2.0, ["main"]), (3.0, ["main", "a"])]
    assert sol.to_events(samples) == [
        S("start", 1.0, "main"), S("start", 1.0, "a"),
        S("end", 2.0, "a"),
        S("start", 3.0, "a"),
    ]


def test_outer_frame_changes_so_everything_under_it_restarts():
    samples = [(1.0, ["main", "a", "x"]), (2.0, ["main", "b", "x"])]
    assert sol.to_events(samples) == [
        S("start", 1.0, "main"), S("start", 1.0, "a"), S("start", 1.0, "x"),
        S("end", 2.0, "x"), S("end", 2.0, "a"),
        S("start", 2.0, "b"), S("start", 2.0, "x"),
    ]
