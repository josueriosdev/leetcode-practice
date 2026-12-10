# Level 2: hall buttons with a direction

About 15 minutes. Everything from level 1 still applies.

### `call(floor, direction) -> None`
Someone waiting on `floor` presses the hall button for `"up"` or `"down"`.
Raise `ValueError` for a floor outside the building, a direction that is not
`"up"` or `"down"`, `"up"` on the top floor, or `"down"` on floor 0. Calling
the same floor and direction again changes nothing until it is served.

### Rules that change
The car now has two kinds of stops, inside presses (level 1) and hall calls.
Both count as stops when deciding where to move and what is "ahead".

When the car is on a floor with a hall call, it serves the call only if at
least one of these is true.

- The car has no direction.
- The call's direction is the same as the car's direction.
- Nothing else is ahead of the car in its current direction. This floor is the
  far end of the trip, so the car turns here.

Otherwise the car leaves the call waiting and comes back for it later.

When the doors open on a floor, three things happen.

- The inside stop on that floor, if any, is removed.
- Every hall call on that floor that can be served right now is removed.
- If the removed hall calls all point the same way, the car's direction
  becomes that way. If they point both ways, the direction does not change.
  For hall calls, this replaces level 1's rule that opening the doors does
  not change the direction.

Inside presses are always served, as in level 1. Opening the doors for an
inside press does **not** remove a hall call on that floor that cannot be
served yet.

## Examples

`ElevatorSystem(10)`. The down call at 4 is passed on the way up and served on
the way back:

| tick | call | `status()` after |
|---|---|---|
| 0 | `press(7)` |  |
| 1 | `step()` | `(1, 'up')` |
| 1 | `call(4, 'down')` |  |
| 2 | `step()` | `(2, 'up')` |
| 3 | `step()` | `(3, 'up')` |
| 4 | `step()` | `(4, 'up')` |
| 5 | `step()` | `(5, 'up')` |
| 6 | `step()` | `(6, 'up')` |
| 7 | `step()` | `(7, 'up')` |
| 8 | `step()` | `(7, 'doors_open')` |
| 9 | `step()` | `(6, 'down')` |
| 10 | `step()` | `(5, 'down')` |
| 11 | `step()` | `(4, 'down')` |
| 12 | `step()` | `(4, 'doors_open')` |
| 13 | `step()` | `(4, 'idle')` |

The only stop is a down call at 5. The car has no direction, heads up toward
it, and serves it because nothing is beyond it:

| tick | call | `status()` after |
|---|---|---|
| 0 | `call(5, 'down')` |  |
| 1 | `step()` | `(1, 'up')` |
| 2 | `step()` | `(2, 'up')` |
| 3 | `step()` | `(3, 'up')` |
| 4 | `step()` | `(4, 'up')` |
| 5 | `step()` | `(5, 'up')` |
| 6 | `step()` | `(5, 'doors_open')` |
| 7 | `step()` | `(5, 'idle')` |
