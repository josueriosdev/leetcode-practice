# Level 1: one car, inside buttons

About 15 minutes.

The building has floors `0` to `num_floors - 1`. Time moves only when you call
`step()`. Nothing happens between steps.

### `ElevatorSystem(num_floors)`
The building has one car, which starts idle at floor `0`. Raise `ValueError`
if `num_floors` is less than 1.

### `press(floor) -> None`
Someone inside the car presses the button for `floor`. That floor becomes a
stop. Pressing a floor that is already a stop changes nothing. Raise
`ValueError` for a floor outside the building.

### `step() -> None`
Run one tick. The car does **exactly one** of these things, checked in this
order.

1. **Open the doors**, if the floor it is on is a stop. The stop is removed.
   The state for this tick is `"doors_open"`.
2. **Move one floor**, if there are stops anywhere else. The state for this
   tick is `"up"` or `"down"`, and the car is now on the new floor.
3. **Do nothing.** The state is `"idle"`.

So arriving at a stop takes one tick (the move) and opening the doors takes the
next tick. The doors are open for exactly one tick.

### Which way it moves
- A car that is already going one way keeps going that way while any stop is
  still ahead of it (strictly above when going up, strictly below when going
  down). Only when nothing is left ahead does it turn around.
- Opening the doors does not change the direction. Becoming idle clears it.
- A car with no direction heads toward the nearest stop. If two stops are
  equally near, it goes up.

### `status() -> tuple[int, str]`
Return `(floor, state)`. `state` is the state from the most recent `step()`,
one of `"idle"`, `"up"`, `"down"` or `"doors_open"`. Before the first step,
`status()` returns `(0, "idle")`.

## Examples

`ElevatorSystem(6)`, someone presses 3:

| tick | call | `status()` after |
|---|---|---|
| 0 | `press(3)` |  |
| 1 | `step()` | `(1, 'up')` |
| 2 | `step()` | `(2, 'up')` |
| 3 | `step()` | `(3, 'up')` |
| 4 | `step()` | `(3, 'doors_open')` |
| 5 | `step()` | `(3, 'idle')` |

Pressing the floor the idle car is on opens the doors on the next step:

| tick | call | `status()` after |
|---|---|---|
| 0 | `press(0)` |  |
| 1 | `step()` | `(0, 'doors_open')` |
| 2 | `step()` | `(0, 'idle')` |

`ElevatorSystem(8)`. Floor 1 is pressed while the car is going up, so the car
finishes the stop at 4 first:

| tick | call | `status()` after |
|---|---|---|
| 0 | `press(4)` |  |
| 0 | `press(2)` |  |
| 1 | `step()` | `(1, 'up')` |
| 2 | `step()` | `(2, 'up')` |
| 3 | `step()` | `(2, 'doors_open')` |
| 3 | `press(1)` |  |
| 4 | `step()` | `(3, 'up')` |
| 5 | `step()` | `(4, 'up')` |
| 6 | `step()` | `(4, 'doors_open')` |
| 7 | `step()` | `(3, 'down')` |
| 8 | `step()` | `(2, 'down')` |
| 9 | `step()` | `(1, 'down')` |
| 10 | `step()` | `(1, 'doors_open')` |
| 11 | `step()` | `(1, 'idle')` |
