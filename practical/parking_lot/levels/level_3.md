# Level 3: floors

About 15 minutes. Everything from levels 1 and 2 still applies.

### `ParkingLot(spots, pricing=None)`
`spots` can now also be a list of dicts, one per floor. Floor numbers are list
indexes, starting at 0. A single dict still works and is floor 0.

```python
ParkingLot([{"small": 1, "medium": 1}, {"medium": 2, "large": 1}])
```

## Rules that change

- `park` still picks the **smallest size** that fits and has a free spot on
  **any** floor. Among floors with that size free, it uses the lowest floor.
- A smaller size on a higher floor beats a bigger size on a lower floor.

### `available(size, floor=None) -> int`
With no `floor`, returns the free spots of that size on all floors together.
With a `floor`, counts only that floor. Raise `ValueError` for an unknown size
or a floor that does not exist, including a negative floor number.

### `find_vehicle(vehicle_id) -> tuple[int, str] | None`
Returns where a parked vehicle is, as `(floor, spot_size)`, or `None` if it is
not parked.

## Example

| call | returns |
|---|---|
| `lot = ParkingLot([{"large": 1}, {"medium": 1}])` | |
| `lot.park(0, "c1", "car")` | `"ticket1"` |
| `lot.find_vehicle("c1")` | `(1, "medium")` |
| `lot.park(1, "c2", "car")` | `"ticket2"` |
| `lot.find_vehicle("c2")` | `(0, "large")` |
| `lot.available("large")` | `0` |
| `lot.available("medium", 1)` | `0` |
