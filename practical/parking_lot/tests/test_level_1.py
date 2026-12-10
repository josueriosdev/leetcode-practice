"""Level 1: park, leave, available."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def lot(small=1, medium=1, large=1):
    return sol.ParkingLot({"small": small, "medium": medium, "large": large})


def test_example():
    p = lot()
    assert p.park(0, "m1", "motorcycle") == "ticket1"
    assert p.park(1, "m2", "motorcycle") == "ticket2"
    assert p.park(2, "c1", "car") == "ticket3"
    assert p.park(3, "t1", "truck") is None
    assert p.available("large") == 0
    assert p.leave(4, "ticket3") is True
    assert p.leave(5, "ticket3") is False
    assert p.park(6, "t1", "truck") == "ticket4"


def test_smallest_size_that_fits():
    p = lot(small=1, medium=1, large=1)
    p.park(0, "m1", "motorcycle")
    assert (p.available("small"), p.available("medium"), p.available("large")) == (0, 1, 1)
    p.park(1, "c1", "car")
    assert (p.available("medium"), p.available("large")) == (0, 1)


def test_car_never_uses_small():
    p = lot(small=5, medium=0, large=0)
    assert p.park(0, "c1", "car") is None
    assert p.available("small") == 5


def test_truck_only_fits_large():
    p = lot(small=3, medium=3, large=1)
    assert p.park(0, "t1", "truck") == "ticket1"
    assert p.park(1, "t2", "truck") is None
    assert (p.available("small"), p.available("medium")) == (3, 3)


def test_missing_sizes_have_no_spots():
    p = sol.ParkingLot({"large": 1})
    assert p.available("small") == 0
    assert p.park(0, "m1", "motorcycle") == "ticket1"
    assert p.available("large") == 0


def test_same_vehicle_cannot_park_twice():
    p = lot(medium=2)
    p.park(0, "c1", "car")
    assert p.park(1, "c1", "car") is None
    assert p.available("medium") == 1


def test_failed_park_does_not_use_a_ticket_number():
    p = lot(small=0, medium=1, large=0)
    assert p.park(0, "c1", "car") == "ticket1"
    assert p.park(1, "c2", "car") is None
    p.leave(2, "ticket1")
    assert p.park(3, "c2", "car") == "ticket2"


def test_leave_frees_the_spot_and_vehicle_can_return():
    p = lot(small=0, medium=1, large=0)
    t = p.park(0, "c1", "car")
    assert p.leave(1, t) is True
    assert p.available("medium") == 1
    assert p.park(2, "c1", "car") == "ticket2"
    assert p.leave(3, t) is False
    assert p.available("medium") == 0


def test_leave_unknown_ticket():
    p = lot()
    assert p.leave(0, "ticket1") is False
    assert p.leave(1, "nonsense") is False


def test_invalid_input_raises():
    p = lot()
    with pytest.raises(ValueError):
        p.park(0, "b1", "bus")
    with pytest.raises(ValueError):
        p.available("huge")
    assert p.park(1, "c1", "car") == "ticket1"
