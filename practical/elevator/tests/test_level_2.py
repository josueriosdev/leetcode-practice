"""Level 2: hall calls with a direction."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def run(s, n, car=0):
    out = []
    for _ in range(n):
        s.step()
        out.append(s.status(car) if car else s.status())
    return out


def test_call_going_the_same_way_is_served_on_the_way():
    s = sol.ElevatorSystem(10)
    s.press(6)
    s.call(3, "up")
    assert run(s, 4) == [(1, "up"), (2, "up"), (3, "up"), (3, "doors_open")]
    assert run(s, 4) == [(4, "up"), (5, "up"), (6, "up"), (6, "doors_open")]


def test_opposite_call_is_passed_then_served_on_the_way_back():
    s = sol.ElevatorSystem(10)
    s.press(7)
    first = run(s, 1)
    s.call(4, "down")
    assert first + run(s, 12) == [
        (1, "up"), (2, "up"), (3, "up"), (4, "up"), (5, "up"), (6, "up"), (7, "up"),
        (7, "doors_open"), (6, "down"), (5, "down"), (4, "down"), (4, "doors_open"), (4, "idle"),
    ]


def test_far_end_call_in_the_other_direction_is_where_it_turns():
    s = sol.ElevatorSystem(10)
    s.call(5, "down")
    assert run(s, 7) == [(1, "up"), (2, "up"), (3, "up"), (4, "up"), (5, "up"), (5, "doors_open"), (5, "idle")]


def test_idle_car_serves_a_call_on_its_own_floor():
    s = sol.ElevatorSystem(10)
    s.call(0, "up")
    assert run(s, 2) == [(0, "doors_open"), (0, "idle")]


def test_serving_a_call_sets_the_direction():
    s = sol.ElevatorSystem(10)
    s.call(5, "down")
    run(s, 6)
    s.press(8)
    s.press(2)
    assert run(s, 2) == [(4, "down"), (3, "down")]


def test_inside_press_does_not_clear_a_call_that_must_wait():
    s = sol.ElevatorSystem(10)
    s.press(3)
    s.press(6)
    s.call(3, "down")
    out = run(s, 14)
    assert out[2:4] == [(3, "up"), (3, "doors_open")]
    assert out[6:8] == [(6, "up"), (6, "doors_open")]
    assert out[8:12] == [(5, "down"), (4, "down"), (3, "down"), (3, "doors_open")]
    assert out[12] == (3, "idle")


def test_up_and_down_calls_on_one_floor():
    s = sol.ElevatorSystem(10)
    s.call(4, "up")
    s.call(4, "down")
    s.press(7)
    out = run(s, 14)
    assert out[3:5] == [(4, "up"), (4, "doors_open")]
    assert out[7:9] == [(7, "up"), (7, "doors_open")]
    assert out[9:13] == [(6, "down"), (5, "down"), (4, "down"), (4, "doors_open")]
    assert out[13] == (4, "idle")


def test_calling_twice_is_one_call():
    s = sol.ElevatorSystem(10)
    s.call(2, "up")
    s.call(2, "up")
    assert run(s, 4) == [(1, "up"), (2, "up"), (2, "doors_open"), (2, "idle")]


def test_bad_calls_raise():
    s = sol.ElevatorSystem(5)
    for floor, direction in ((5, "up"), (-1, "down"), (2, "sideways"), (4, "up"), (0, "down")):
        with pytest.raises(ValueError):
            s.call(floor, direction)


def test_idle_car_serves_both_calls_on_its_floor_and_keeps_no_direction():
    s = sol.ElevatorSystem(10)
    s.press(4)
    run(s, 6)
    s.call(4, "up")
    s.call(4, "down")
    s.press(3)
    s.press(6)
    assert run(s, 3) == [(4, "doors_open"), (3, "down"), (3, "doors_open")]
