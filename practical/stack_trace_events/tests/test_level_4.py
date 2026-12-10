"""Level 4: TraceBuilder, streaming."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def S(kind, ts, name):
    return (kind, ts, name)


def test_level_example_step_by_step():
    b = sol.TraceBuilder(min_samples=2)
    assert b.add(1.0, ["main"]) == []
    assert b.add(2.0, ["main", "a"]) == [S("start", 1.0, "main")]
    assert b.add(3.0, ["main", "b"]) == []
    assert b.add(4.0, ["main", "b"]) == [S("start", 3.0, "b")]
    assert b.add(5.0, ["main"]) == [S("end", 5.0, "b")]
    assert b.finish(6.0) == [S("end", 6.0, "main")]


def test_default_min_samples_emits_immediately():
    b = sol.TraceBuilder()
    assert b.add(1.0, ["main", "a"]) == [S("start", 1.0, "main"), S("start", 1.0, "a")]
    assert b.add(2.0, ["main", "b"]) == [S("end", 2.0, "a"), S("start", 2.0, "b")]
    assert b.add(3.0, ["main", "b"]) == []


def test_each_call_returns_only_new_events():
    b = sol.TraceBuilder()
    b.add(1.0, ["m"])
    assert b.add(2.0, ["m"]) == []
    assert b.add(3.0, []) == [S("end", 3.0, "m")]
    assert b.add(4.0, []) == []


def test_unconfirmed_frames_never_end_at_finish():
    b = sol.TraceBuilder(min_samples=3)
    b.add(1.0, ["m"])
    b.add(2.0, ["m", "x"])
    assert b.add(3.0, ["m", "x"]) == [S("start", 1.0, "m")]
    assert b.finish(4.0) == [S("end", 4.0, "m")]


def test_finish_with_nothing_running():
    b = sol.TraceBuilder()
    b.add(1.0, [])
    assert b.finish(2.0) == []


def test_timestamps_must_increase():
    b = sol.TraceBuilder()
    b.add(2.0, ["m"])
    with pytest.raises(ValueError):
        b.add(2.0, ["m"])
    with pytest.raises(ValueError):
        b.add(1.0, ["m"])


def test_finish_before_last_sample_raises():
    b = sol.TraceBuilder()
    b.add(5.0, ["m"])
    with pytest.raises(ValueError):
        b.finish(4.0)


SAMPLES = [
    (1.0, ["m", "a", "a"]), (2.0, ["m", "a", "a"]), (3.0, ["m", "a"]), (4.0, ["m", "b"]),
    (5.0, ["m", "b", "a"]), (6.0, ["m", "b", "a"]), (7.0, ["m", "b", "a"]), (8.0, []),
    (9.0, ["m"]), (10.0, ["m", "c"]),
]


@pytest.mark.parametrize("min_samples", [1, 2, 3])
def test_streaming_matches_to_events(min_samples):
    b = sol.TraceBuilder(min_samples=min_samples)
    streamed = []
    for ts, stack in SAMPLES:
        streamed += b.add(ts, stack)
    streamed += b.finish(11.0)
    assert streamed == sol.to_events(SAMPLES, finish=11.0, min_samples=min_samples)


def test_builders_are_independent():
    one, two = sol.TraceBuilder(), sol.TraceBuilder()
    one.add(1.0, ["m"])
    assert two.add(1.0, ["x"]) == [S("start", 1.0, "x")]
    assert two.finish(2.0) == [S("end", 2.0, "x")]


def test_finish_at_last_timestamp_is_allowed():
    b = sol.TraceBuilder()
    b.add(5.0, ["m"])
    assert b.finish(5.0) == [("end", 5.0, "m")]


def test_finish_with_no_samples():
    assert sol.TraceBuilder().finish(1.0) == []
