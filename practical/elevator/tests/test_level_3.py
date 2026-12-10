"""Level 3: several cars and a pluggable dispatcher."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def steps(s, n):
    for _ in range(n):
        s.step()


def test_one_car_still_works_as_before():
    s = sol.ElevatorSystem(6)
    s.press(2)
    steps(s, 3)
    assert s.status() == (2, "doors_open")
    assert s.call(4, "down") == 0


def test_cars_move_independently():
    s = sol.ElevatorSystem(10, num_cars=2)
    s.press(3, car=0)
    s.press(1, car=1)
    steps(s, 2)
    assert (s.status(0), s.status(1)) == ((2, "up"), (1, "doors_open"))
    steps(s, 2)
    assert (s.status(0), s.status(1)) == ((3, "doors_open"), (1, "idle"))


def test_default_picks_the_nearest_car_that_fits():
    s = sol.ElevatorSystem(10, num_cars=2)
    s.press(8, car=1)
    steps(s, 3)
    assert s.call(5, "up") == 1
    assert s.call(2, "up") == 0


def test_default_ties_go_to_the_lower_car():
    s = sol.ElevatorSystem(10, num_cars=3)
    assert s.call(4, "up") == 0


def test_default_falls_back_to_the_nearest_car_when_none_fit():
    s = sol.ElevatorSystem(10, num_cars=2)
    s.press(9, car=1)
    steps(s, 2)
    s.press(9, car=0)
    steps(s, 2)
    assert (s.status(0), s.status(1)) == ((2, "up"), (4, "up"))
    assert s.call(9, "down") == 1


def test_car_moving_away_does_not_fit():
    s = sol.ElevatorSystem(10, num_cars=2)
    s.press(9, car=0)
    steps(s, 4)
    assert s.status(0) == (4, "up")
    assert s.call(3, "up") == 1


def test_car_going_the_other_way_does_not_fit_even_if_near():
    s = sol.ElevatorSystem(10, num_cars=2)
    s.press(4, car=0)
    steps(s, 6)
    s.press(0, car=0)
    steps(s, 1)
    assert s.status(0) == (3, "down")
    assert s.call(5, "up") == 1


def test_only_the_chosen_car_serves_the_call():
    s = sol.ElevatorSystem(10, num_cars=2)
    s.press(8, car=1)
    steps(s, 3)
    s.call(5, "up")
    steps(s, 3)
    assert s.status(1) == (5, "doors_open")
    assert s.status(0) == (0, "idle")


class Always:
    def __init__(self, car):
        self.car = car

    def choose(self, cars, floor, direction):
        return self.car


class RoundRobin:
    def __init__(self):
        self.n = 0

    def choose(self, cars, floor, direction):
        car = cars[self.n % len(cars)].index
        self.n += 1
        return car


def test_custom_dispatcher_is_used():
    s = sol.ElevatorSystem(10, num_cars=2, dispatcher=Always(1))
    assert s.call(0, "up") == 1
    steps(s, 1)
    assert (s.status(0), s.status(1)) == ((0, "idle"), (0, "doors_open"))


def test_round_robin_dispatcher():
    s = sol.ElevatorSystem(10, num_cars=3, dispatcher=RoundRobin())
    assert [s.call(f, "up") for f in (1, 2, 3, 4)] == [0, 1, 2, 0]


def test_dispatcher_sees_snapshots_of_every_car():
    seen = []

    class Spy:
        def choose(self, cars, floor, direction):
            seen.append([(c.index, c.floor, c.state, c.direction, c.stops) for c in cars])
            return 0

    s = sol.ElevatorSystem(10, num_cars=2, dispatcher=Spy())
    s.press(5, car=1)
    s.press(2, car=1)
    steps(s, 1)
    s.call(7, "down")
    assert seen == [[(0, 0, "idle", None, ()), (1, 1, "up", "up", (2, 5))]]
    s.call(3, "up")
    assert seen[1][0] == (0, 0, "idle", None, (7,))


def test_bad_dispatcher_choice_and_bad_cars_raise():
    s = sol.ElevatorSystem(10, num_cars=2, dispatcher=Always(5))
    with pytest.raises(ValueError):
        s.call(3, "up")
    s = sol.ElevatorSystem(10, num_cars=2)
    with pytest.raises(ValueError):
        s.press(3, car=2)
    with pytest.raises(ValueError):
        s.status(-1)
    with pytest.raises(ValueError):
        sol.ElevatorSystem(10, num_cars=0)


def test_car_at_the_call_floor_going_that_way_fits():
    s = sol.ElevatorSystem(10, num_cars=2)
    s.press(9, car=0)
    steps(s, 3)
    assert s.status(0) == (3, "up")
    assert s.call(3, "up") == 0


def test_fitting_uses_direction_not_state():
    s = sol.ElevatorSystem(10, num_cars=2)
    s.press(3, car=0)
    steps(s, 4)
    assert s.status(0) == (3, "doors_open")
    assert s.call(2, "down") == 1
    s = sol.ElevatorSystem(10, num_cars=2)
    s.press(0, car=0)
    steps(s, 1)
    assert s.status(0) == (0, "doors_open")
    assert s.call(5, "up") == 0


def test_repeating_a_waiting_call_keeps_its_car():
    s = sol.ElevatorSystem(10, num_cars=3, dispatcher=RoundRobin())
    assert s.call(5, "up") == 0
    assert s.call(5, "up") == 0
    assert s.call(6, "up") == 1


def test_snapshot_lists_each_floor_once():
    seen = []

    class Spy:
        def choose(self, cars, floor, direction):
            seen.append(cars[0].stops)
            return 0

    s = sol.ElevatorSystem(10, dispatcher=Spy())
    s.press(5)
    s.call(5, "up")
    s.call(2, "up")
    assert seen[1] == (5,)
