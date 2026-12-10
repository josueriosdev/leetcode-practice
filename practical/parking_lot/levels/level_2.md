# Level 2: fees with pluggable pricing

About 15 minutes. Everything from level 1 still applies, and `park` and
`leave` keep their signatures and return values.

Timestamps are minutes. A stay lasts `leave timestamp - park timestamp`
minutes.

### Pricing objects
A pricing object is anything with this method.

```python
def price(self, spot_size: str, minutes: int) -> int: ...
```

The price depends on the **spot** size, not the vehicle type. A motorcycle in
a large spot pays the large price.

### `HourlyPricing()`
Write this class. It is the default pricing, and it charges for every started
hour at these rates.

| spot size | per hour |
|---|---|
| small | 2 |
| medium | 3 |
| large | 5 |

0 minutes costs 0. 1 to 60 minutes is one hour, 61 to 120 is two hours, and so on.

### `ParkingLot(spots, pricing=None)`
The lot now takes an optional pricing object. When none is given it uses
`HourlyPricing()`.

### `fee(timestamp, ticket) -> int | None`
- For a vehicle still parked, returns what it would pay if it left at
  `timestamp`. This does not make it leave.
- For a ticket whose vehicle has left, returns what it paid when it left.
  `timestamp` is ignored.
- For an unknown ticket, returns `None`.

`leave` charges the fee at the moment it is called.

### `total_revenue() -> int`
Returns the sum of every fee charged by `leave` so far. Vehicles still parked
do not count.

## Example

| call | returns |
|---|---|
| `HourlyPricing().price("medium", 61)` | `6` |
| `lot = ParkingLot({"medium": 1, "large": 1})` | |
| `lot.park(0, "c1", "car")` | `"ticket1"` |
| `lot.fee(30, "ticket1")` | `3` |
| `lot.leave(90, "ticket1")` | `True` |
| `lot.fee(500, "ticket1")` | `6` |
| `lot.total_revenue()` | `6` |
