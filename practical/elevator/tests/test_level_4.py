"""Level 4: out of service, and door history."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def steps(s, n):
    for _ in range(n):
        s.step()


def test_history_lists_door_openings_in_order():
    s = sol.ElevatorSystem(10)
    s.press(3)
    s.press(5)
    steps(s, 8)
    s.press(1)
    steps(s, 6)
    assert s.history() == [3, 5, 1]
    assert s.history(0) == [3, 5, 1]


def test_out_of_service_while_moving_lets_people_out_then_idles():
    s = sol.ElevatorSystem(10, num_cars=2)
    s.press(6, car=0)
    steps(s, 2)
    s.set_out_of_service(0, True)
    s.step()
    assert s.status(0) == (2, "doors_open")
    s.step()
    assert s.status(0) == (2, "idle")
    steps(s, 5)
    assert s.status(0) == (2, "idle")
    assert s.history(0) == [2]


def test_its_hall_calls_go_to_another_car():
    s = sol.ElevatorSystem(10, num_cars=2)
    s.press(6, car=0)
    steps(s, 2)
    assert s.call(7, "up") == 0
    s.set_out_of_service(0, True)
    steps(s, 8)
    assert s.status(1) == (7, "doors_open")
    assert 7 not in s.history(0)


def test_calls_are_handed_back_in_the_order_they_were_made():
    order = []

    class Log:
        def choose(self, cars, floor, direction):
            order.append(floor)
            return cars[-1].index

    s = sol.ElevatorSystem(10, num_cars=2, dispatcher=Log())
    s.call(3, "up")
    s.call(8, "down")
    s.call(5, "up")
    order.clear()
    s.set_out_of_service(1, True)
    assert order == [3, 8, 5]


def test_dispatcher_never_sees_an_out_of_service_car():
    seen = []

    class Spy:
        def choose(self, cars, floor, direction):
            seen.append([c.index for c in cars])
            return cars[0].index

    s = sol.ElevatorSystem(10, num_cars=3, dispatcher=Spy())
    s.set_out_of_service(0, True)
    assert s.call(4, "up") == 1
    assert seen == [[1, 2]]


def test_choosing_an_out_of_service_car_raises():
    class Zero:
        def choose(self, cars, floor, direction):
            return 0

    s = sol.ElevatorSystem(10, num_cars=2, dispatcher=Zero())
    s.set_out_of_service(0, True)
    with pytest.raises(ValueError):
        s.call(4, "up")


def test_presses_for_an_out_of_service_car_are_ignored():
    s = sol.ElevatorSystem(10, num_cars=2)
    s.set_out_of_service(1, True)
    s.press(5, car=1)
    steps(s, 6)
    assert s.status(1) == (0, "idle")
    assert s.history(1) == []


def test_idle_or_open_car_taken_out_does_not_open_again():
    s = sol.ElevatorSystem(10, num_cars=2)
    s.set_out_of_service(0, True)
    s.step()
    assert s.status(0) == (0, "idle")
    s.press(1, car=1)
    steps(s, 2)
    assert s.status(1) == (1, "doors_open")
    s.set_out_of_service(1, True)
    s.step()
    assert s.status(1) == (1, "idle")
    assert s.history(1) == [1]


def test_no_car_in_service_drops_calls():
    s = sol.ElevatorSystem(10)
    s.call(5, "up")
    s.set_out_of_service(0, True)
    assert s.call(3, "up") is None
    s.set_out_of_service(0, False)
    steps(s, 6)
    assert s.history() == []


def test_back_in_service_takes_calls_again():
    s = sol.ElevatorSystem(10, num_cars=2)
    s.set_out_of_service(0, True)
    s.set_out_of_service(0, True)
    assert s.call(2, "up") == 1
    s.set_out_of_service(0, False)
    s.set_out_of_service(1, True)
    assert s.call(3, "up") == 0
    steps(s, 5)
    assert s.status(0) == (3, "doors_open")
    assert s.history(0) == [2, 3]   # car 1's call at 2 was handed to car 0
    with pytest.raises(ValueError):
        s.set_out_of_service(5, True)


def test_dropped_stops_do_not_come_back():
    s = sol.ElevatorSystem(10, num_cars=2)
    s.press(6, car=0)
    steps(s, 2)
    s.set_out_of_service(0, True)
    steps(s, 2)
    s.set_out_of_service(0, False)
    steps(s, 6)
    assert s.status(0) == (2, "idle")
    assert s.history(0) == [2]


def test_back_in_service_before_the_next_step_still_lets_people_out():
    s = sol.ElevatorSystem(10, num_cars=2)
    s.press(6, car=0)
    steps(s, 2)
    s.set_out_of_service(0, True)
    s.set_out_of_service(0, False)
    s.step()
    assert s.status(0) == (2, "doors_open")
    assert s.history(0) == [2]
