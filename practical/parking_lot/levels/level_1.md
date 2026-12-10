# Level 1: parking and leaving

About 15 minutes. `timestamp` is accepted but not used until level 2.

### `ParkingLot(spots)`
`spots` maps a spot size to how many spots of that size there are, for
example `{"small": 2, "medium": 3, "large": 1}`. The sizes are `"small"`,
`"medium"` and `"large"`. A size that is left out has 0 spots.

### `park(timestamp, vehicle_id, vehicle_type) -> str | None`
Park a vehicle and return a ticket id.

| vehicle type | fits in |
|---|---|
| `"motorcycle"` | small, medium, large |
| `"car"` | medium, large |
| `"truck"` | large |

- Always use the **smallest** size that fits and has a free spot.
- Return `None` if no spot fits, or if the vehicle is already parked.
- Raise `ValueError` for any other vehicle type.
- Ticket ids are `"ticket1"`, `"ticket2"`, ... in the order vehicles were
  parked. A failed `park` does not use up a number.

### `leave(timestamp, ticket) -> bool`
The vehicle with that ticket leaves, its spot is free again, and `leave`
returns `True`. Return `False` if the ticket does not exist or was already
used to leave. A vehicle that has
left can park again and gets a new ticket.

### `available(size) -> int`
Returns how many spots of that size are free. Raise `ValueError` for an unknown size.

## Example

| call | returns |
|---|---|
| `lot = ParkingLot({"small": 1, "medium": 1, "large": 1})` | |
| `lot.park(0, "m1", "motorcycle")` | `"ticket1"` (small) |
| `lot.park(1, "m2", "motorcycle")` | `"ticket2"` (medium, small is full) |
| `lot.park(2, "c1", "car")` | `"ticket3"` (large) |
| `lot.park(3, "t1", "truck")` | `None` |
| `lot.available("large")` | `0` |
| `lot.leave(4, "ticket3")` | `True` |
| `lot.leave(5, "ticket3")` | `False` |
| `lot.park(6, "t1", "truck")` | `"ticket4"` |
