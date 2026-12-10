"""Level 3: floors, available by floor, find_vehicle."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def test_example():
    p = sol.ParkingLot([{"large": 1}, {"medium": 1}])
    assert p.park(0, "c1", "car") == "ticket1"
    assert p.find_vehicle("c1") == (1, "medium")
    assert p.park(1, "c2", "car") == "ticket2"
    assert p.find_vehicle("c2") == (0, "large")
    assert p.available("large") == 0
    assert p.available("medium", 1) == 0


def test_lowest_floor_first_within_a_size():
    p = sol.ParkingLot([{"medium": 1}, {"medium": 1}, {"medium": 1}])
    p.park(0, "a", "car")
    p.park(1, "b", "car")
    assert p.find_vehicle("a") == (0, "medium")
    assert p.find_vehicle("b") == (1, "medium")


def test_smaller_size_on_higher_floor_wins():
    p = sol.ParkingLot([{"large": 2}, {"small": 1}])
    p.park(0, "m1", "motorcycle")
    assert p.find_vehicle("m1") == (1, "small")


def test_freed_lower_floor_is_used_again():
    p = sol.ParkingLot([{"medium": 1}, {"medium": 1}])
    t = p.park(0, "a", "car")
    p.park(1, "b", "car")
    p.leave(2, t)
    p.park(3, "c", "car")
    assert p.find_vehicle("c") == (0, "medium")


def test_available_totals_and_per_floor():
    p = sol.ParkingLot([{"small": 2, "medium": 1}, {"medium": 2, "large": 1}])
    assert p.available("medium") == 3
    assert p.available("medium", 0) == 1
    assert p.available("medium", 1) == 2
    assert p.available("large", 0) == 0
    p.park(0, "c1", "car")
    assert (p.available("medium", 0), p.available("medium")) == (0, 2)


def test_bad_floor_or_size_raises():
    p = sol.ParkingLot([{"small": 1}])
    with pytest.raises(ValueError):
        p.available("small", 1)
    with pytest.raises(ValueError):
        p.available("small", -1)
    with pytest.raises(ValueError):
        p.available("tiny", 0)


def test_find_vehicle_not_parked():
    p = sol.ParkingLot([{"medium": 1}])
    assert p.find_vehicle("ghost") is None
    t = p.park(0, "c1", "car")
    p.leave(1, t)
    assert p.find_vehicle("c1") is None


def test_single_dict_is_floor_zero():
    p = sol.ParkingLot({"medium": 1})
    p.park(0, "c1", "car")
    assert p.find_vehicle("c1") == (0, "medium")
    assert p.available("medium", 0) == 0


def test_full_across_floors():
    p = sol.ParkingLot([{"large": 1}, {"large": 1}])
    assert p.park(0, "t1", "truck") == "ticket1"
    assert p.park(1, "t2", "truck") == "ticket2"
    assert p.park(2, "t3", "truck") is None


def test_fees_still_work_with_floors():
    p = sol.ParkingLot([{"small": 1}, {"large": 1}])
    t = p.park(0, "t1", "truck")
    p.leave(61, t)
    assert p.total_revenue() == 10
