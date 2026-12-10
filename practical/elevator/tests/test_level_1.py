"""Level 1: one car, inside buttons, step and status."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def run(s, n):
    """Step n times and return the status after each step."""
    out = []
    for _ in range(n):
        s.step()
        out.append(s.status())
    return out


def test_starts_idle_at_floor_0():
    s = sol.ElevatorSystem(5)
    assert s.status() == (0, "idle")
    s.step()
    assert s.status() == (0, "idle")


def test_trip_to_one_floor():
    s = sol.ElevatorSystem(6)
    s.press(3)
    assert run(s, 5) == [(1, "up"), (2, "up"), (3, "up"), (3, "doors_open"), (3, "idle")]


def test_pressing_the_current_floor_opens_the_doors():
    s = sol.ElevatorSystem(6)
    s.press(0)
    assert run(s, 2) == [(0, "doors_open"), (0, "idle")]


def test_doors_open_for_exactly_one_tick_then_it_moves_on():
    s = sol.ElevatorSystem(6)
    s.press(1)
    s.press(2)
    assert run(s, 5) == [(1, "up"), (1, "doors_open"), (2, "up"), (2, "doors_open"), (2, "idle")]


def test_finishes_stops_ahead_before_turning():
    s = sol.ElevatorSystem(8)
    s.press(4)
    s.press(2)
    first = run(s, 3)
    s.press(1)
    assert first + run(s, 8) == [
        (1, "up"), (2, "up"), (2, "doors_open"),
        (3, "up"), (4, "up"), (4, "doors_open"),
        (3, "down"), (2, "down"), (1, "down"), (1, "doors_open"), (1, "idle"),
    ]


def test_press_behind_while_moving_waits_for_the_trip_to_finish():
    s = sol.ElevatorSystem(10)
    s.press(5)
    run(s, 3)
    s.press(1)
    assert [st for st in run(s, 4)] == [(4, "up"), (5, "up"), (5, "doors_open"), (4, "down")]


def test_idle_car_goes_to_the_nearest_stop_and_ties_go_up():
    s = sol.ElevatorSystem(10)
    s.press(4)
    run(s, 6)
    assert s.status() == (4, "idle")
    s.press(2)
    s.press(6)
    assert run(s, 3) == [(5, "up"), (6, "up"), (6, "doors_open")]
    s2 = sol.ElevatorSystem(10)
    s2.press(5)
    run(s2, 7)
    s2.press(8)
    s2.press(4)
    assert run(s2, 2) == [(4, "down"), (4, "doors_open")]


def test_pressing_a_stop_twice_is_one_stop():
    s = sol.ElevatorSystem(5)
    s.press(2)
    s.press(2)
    assert run(s, 4) == [(1, "up"), (2, "up"), (2, "doors_open"), (2, "idle")]


def test_pressing_the_floor_the_car_just_reached():
    s = sol.ElevatorSystem(8)
    s.press(5)
    run(s, 2)
    assert s.status() == (2, "up")
    s.press(2)
    assert run(s, 2) == [(2, "doors_open"), (3, "up")]


def test_going_down_to_floor_0():
    s = sol.ElevatorSystem(5)
    s.press(4)
    run(s, 6)
    s.press(0)
    assert run(s, 6) == [(3, "down"), (2, "down"), (1, "down"), (0, "down"), (0, "doors_open"), (0, "idle")]


def test_bad_input_raises():
    with pytest.raises(ValueError):
        sol.ElevatorSystem(0)
    s = sol.ElevatorSystem(5)
    for bad in (-1, 5):
        with pytest.raises(ValueError):
            s.press(bad)
