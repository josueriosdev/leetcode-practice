"""Level 2: HourlyPricing, fee, total_revenue, pluggable pricing."""

import pytest

from common import load_practical

sol = load_practical(__file__)


@pytest.mark.parametrize("size, minutes, expected", [
    ("small", 0, 0),
    ("small", 1, 2),
    ("medium", 60, 3),
    ("medium", 61, 6),
    ("large", 180, 15),
    ("large", 181, 20),
])
def test_hourly_pricing(size, minutes, expected):
    assert sol.HourlyPricing().price(size, minutes) == expected


def test_default_pricing_example():
    p = sol.ParkingLot({"medium": 1, "large": 1})
    t = p.park(0, "c1", "car")
    assert p.fee(30, t) == 3
    assert p.leave(90, t) is True
    assert p.leave(100, t) is False
    assert p.fee(500, t) == 6
    assert p.total_revenue() == 6


def test_fee_does_not_make_the_vehicle_leave():
    p = sol.ParkingLot({"medium": 1})
    t = p.park(10, "c1", "car")
    p.fee(200, t)
    assert p.available("medium") == 0
    assert p.total_revenue() == 0
    assert p.leave(70, t) is True
    assert p.total_revenue() == 3


def test_price_follows_spot_size_not_vehicle():
    p = sol.ParkingLot({"large": 1})
    t = p.park(0, "m1", "motorcycle")
    p.leave(60, t)
    assert p.fee(0, t) == 5


def test_unknown_ticket_fee():
    assert sol.ParkingLot({"medium": 1}).fee(0, "ticket1") is None


def test_revenue_adds_up_over_stays():
    p = sol.ParkingLot({"small": 1, "medium": 1})
    a = p.park(0, "m1", "motorcycle")
    b = p.park(0, "c1", "car")
    p.leave(120, a)
    p.leave(150, b)
    c = p.park(200, "c2", "car")
    assert p.total_revenue() == 2 * 2 + 3 * 3
    assert p.fee(201, c) == 3


class FlatPricing:
    def price(self, spot_size, minutes):
        return 7


class RecordingPricing:
    def __init__(self):
        self.calls = []

    def price(self, spot_size, minutes):
        self.calls.append((spot_size, minutes))
        return minutes


def test_custom_pricing_is_used():
    p = sol.ParkingLot({"small": 2}, pricing=FlatPricing())
    for i in range(2):
        p.leave(5, p.park(i, f"m{i}", "motorcycle"))
    assert p.total_revenue() == 14


def test_pricing_gets_spot_size_and_minutes():
    rec = RecordingPricing()
    p = sol.ParkingLot({"medium": 1, "large": 1}, pricing=rec)
    p.park(10, "c1", "car")
    t2 = p.park(20, "t1", "truck")
    p.leave(65, t2)
    assert ("large", 45) in rec.calls
    assert p.fee(100, "ticket1") == 90
    assert ("medium", 90) in rec.calls
