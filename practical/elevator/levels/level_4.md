# Level 4: taking a car out of service

About 15 minutes. Everything from levels 1 to 3 still applies.

### `set_out_of_service(car, out) -> None`
`out=True` takes the car out of service. `out=False` puts it back. Setting
the same value twice changes nothing. Raise `ValueError` for an unknown car.

Taking a car out of service has these effects.

- All its inside stops are dropped.
- Each of its hall calls is handed to the dispatcher again, in the order they
  were given to this car, and goes to whichever car is chosen.
- If the car's state is `"up"` or `"down"`, it opens its doors on the next
  step, on the floor it is on, to let people out. After that it is idle.
- If it is idle or its doors are open, it is idle from the next step on.
- While the car is out of service, `press` for that car is ignored, though a
  floor outside the building still raises `ValueError`.
- The dispatcher never sees an out-of-service car, because it is left out of
  the `cars` list entirely. List positions then no longer match car numbers,
  so `choose` must return the snapshot's `index`, not its position.
- If no car is in service, `call` returns `None` and the call is dropped.
  The same happens to calls being handed back when there is nowhere for them
  to go.

A car put back in service starts idle on the floor where it stopped. If it is
put back before its forced door opening, it still opens its doors on the next
step.

### `history(car=0) -> list[int]`
Return every floor where that car opened its doors, in order, since it was
created.
This includes the extra opening when it was taken out of service.

## Example

`ElevatorSystem(10, num_cars=2)`

| call | result |
|---|---|
| `press(6, car=0)`, then `step()` 2 times | car 0 at 2 going up |
| `call(7, "up")` | `0` (both fit, and car 0 is 5 floors away while car 1 is 7) |
| `set_out_of_service(0, True)` | the call at 7 goes to car 1 |
| `step()` | car 0: `(2, "doors_open")` |
| `step()` | car 0: `(2, "idle")` |
| `history(0)` | `[2]` |
| `press(5, car=0)` | ignored |
