# Level 3: several cars and a pluggable dispatcher

About 15 minutes. Everything from levels 1 and 2 still applies to each car.

### `ElevatorSystem(num_floors, num_cars=1, dispatcher=None)`
`num_cars` cars, numbered from `0`, all starting idle at floor `0`. Raise
`ValueError` if `num_cars` is less than 1. `ElevatorSystem(num_floors)` must
still work exactly as before.

### Per-car methods
- `press(floor, car=0)` presses a button inside that car.
- `status(car=0)` returns that car's `(floor, state)`.
- Raise `ValueError` for a car number that does not exist.
- `step()` moves every car one tick. Cars do not affect each other.

### `call(floor, direction) -> int`
A hall call now belongs to exactly one car, chosen at the moment of the call
by the dispatcher. The call is added to that car's hall calls and served by
that car only, using the level 2 rules. Return the chosen car's number. If
that floor and direction is already waiting on a car, `call` returns that
car's number and does not ask the dispatcher.

### The dispatcher
A dispatcher is any object with a `choose` method.

```python
def choose(self, cars, floor, direction) -> int: ...
```

`cars` is a list with one read-only snapshot per car, in car order. Each
snapshot has the attributes below.

| attribute | meaning |
|---|---|
| `index` | the car number |
| `floor` | its current floor |
| `state` | `"idle"`, `"up"`, `"down"` or `"doors_open"`, as `status()` gives |
| `direction` | `"up"`, `"down"`, or `None` if it has no direction |
| `stops` | a sorted tuple of the distinct floors it still has to visit (inside stops and its hall calls) |

`choose` returns the `index` of the chosen car. If it returns anything that is
not the index of a car in the list, `call` raises `ValueError` and nothing is
assigned.

### The default dispatcher
The system uses this dispatcher when `dispatcher` is `None`.

1. A car **fits** the call if it has no direction, or if it is going the
   call's direction and has not passed the floor yet. For an `"up"` call, that
   means its floor is at or below the call's floor. For a `"down"` call, it
   means its floor is at or above the call's floor.
2. Choose the nearest car that fits (fewest floors away). Break ties by the
   lower car number.
3. If no car fits, choose the nearest car of all, ties again by lower number.

## Example

`ElevatorSystem(10, num_cars=2)`. Car 1 is sent to floor 8 first.

| call | returns | why |
|---|---|---|
| `press(8, car=1)`, then `step()` 3 times | | car 1 is at 3 going up, car 0 idle at 0 |
| `call(5, "up")` | `1` | both fit, car 1 is 2 floors away, car 0 is 5 |
| `call(2, "up")` | `0` | car 1 has passed floor 2, so only car 0 fits |
| `step()` | | car 0 starts up toward 2 (at 1), car 1 is at 4 |
| `call(9, "down")` | `1` | both cars are going up, so neither fits, and car 1 is nearer (5 floors against 8) |
