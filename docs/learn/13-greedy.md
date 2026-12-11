# Greedy

[Back to the guide](README.md)

A greedy algorithm builds its answer by taking the choice that looks best right now and never going back on it. When a greedy rule is correct, it is usually the simplest and fastest solution, often a sort followed by one pass. The hard part is knowing whether the rule is correct, so this page shows how to prove one with an exchange argument and how to break a wrong one with a counterexample.

## How it works

### What a greedy choice is

A greedy algorithm repeats one step. It picks a single piece of the answer using a simple rule, commits to it, and is left with a smaller problem of the same kind. A rule like this gives the best answer only when two things hold.

1. Some optimal answer includes the greedy choice. Committing to it never rules out the best result.
2. After the choice, the best way to finish is to solve the smaller problem optimally. Then the same rule can be applied again.

The classic example is choosing the most meetings that do not overlap, using one room. The meetings are half-open, so one that ends at 6 does not clash with one that starts at 6. Several rules sound reasonable. You could take the meeting that starts first, the shortest one, or the one that ends first. Only the last one is correct, and the next two sections show how to tell.

### Exchange argument

An exchange argument proves a greedy rule by showing that any optimal answer can be changed, one swap at a time, into the greedy answer without getting worse.

For meetings, let `g` be the meeting that ends earliest, and let `O` be any optimal schedule whose first meeting is `o1`. Since `g` ends earliest of all meetings, `end(g) <= end(o1)`. Now replace `o1` with `g`. The second meeting in `O` started after `o1` ended, so it also starts after `g` ends, and nothing clashes. The new schedule is valid and has the same number of meetings, so it is also optimal, and it starts with `g`. That proves the first point above. After taking `g`, the rest of the problem is the same problem on the meetings that start at or after `end(g)`, so the same argument applies again.

![Swapping the first meeting of an optimal schedule for the greedy pick](images/13-greedy-1.svg)

A second common form swaps two neighbors. Suppose one machine runs jobs one after another, and you want to minimize the sum of the times at which jobs finish. Take any order where a longer job `a` comes right before a shorter job `b`. Swapping them makes `b` finish `a` time units earlier and `a` finish `b` time units later. Every other job finishes at the same time as before. The total changes by `b - a`, which is negative, so the swap helps. An order with no such pair is sorted by length, so running the shortest job first is optimal.

### Testing a greedy idea with a counterexample

Before you try to prove a rule, try to break it. Most wrong greedy rules fail on an input with three or four items, so a short search for a counterexample saves a lot of time. Look for a case where the rule's first pick blocks several better picks.

![Counterexamples for earliest start and shortest first](images/13-greedy-2.svg)

The earliest start rule fails when one long meeting starts first and covers two short ones. The shortest first rule fails when a short meeting sits across the boundary of two longer meetings that fit together.

When you cannot find a counterexample by hand, let the computer look. Write a brute force that tries every possibility, which is fine for inputs of five or six items. Then run the greedy and the brute force on thousands of small random inputs and stop at the first disagreement. The code below does this. If the search finds nothing, you have good evidence, though not a proof.

A small change to a problem can also break a greedy rule that used to work. If you may take fractions of items to fill a bag of fixed capacity, taking the best value per unit of weight first is optimal. If each item must be taken whole, that rule fails. With capacity 10 and items (weight 6, value 7), (weight 5, value 5) and (weight 5, value 5), the best ratio picks the first item, and then nothing else fits, for a value of 7. Taking the two lighter items gives 10.

## Worked example

Choose the most non-overlapping meetings from `[1, 3), [2, 5), [4, 6), [6, 8), [5, 9), [8, 10)`. Sort by end, then keep each meeting that starts at or after the end of the last kept one.

![Earliest end first on six meetings](images/13-greedy-3.svg)

| Step | Meeting | Last end before | Decision | Last end after |
|---|---|---|---|---|
| 1 | [1, 3) | none | take | 3 |
| 2 | [2, 5) | 3 | 2 < 3, skip | 3 |
| 3 | [4, 6) | 3 | 4 ≥ 3, take | 6 |
| 4 | [6, 8) | 6 | 6 ≥ 6, take | 8 |
| 5 | [5, 9) | 8 | 5 < 8, skip | 8 |
| 6 | [8, 10) | 8 | 8 ≥ 8, take | 10 |

The greedy keeps 4 meetings, and the brute force in the code confirms that 4 is the most possible. Each choice leaves the room free as early as possible, which is exactly what the exchange argument says can never hurt.

## Code

```python
import random
from itertools import combinations


def max_meetings(meetings):
    chosen, last_end = [], float("-inf")
    for start, end in sorted(meetings, key=lambda m: m[1]):
        if start >= last_end:
            chosen.append((start, end))
            last_end = end
    return chosen


def brute_force(meetings):
    for size in range(len(meetings), 0, -1):
        for group in combinations(sorted(meetings), size):
            if all(a[1] <= b[0] for a, b in zip(group, group[1:])):
                return size
    return 0


def find_counterexample(greedy, brute, trials=2000):
    for _ in range(trials):
        meetings = []
        for _ in range(random.randint(0, 6)):
            s = random.randint(0, 10)
            meetings.append((s, s + random.randint(1, 5)))
        if len(greedy(meetings)) != brute(meetings):
            return meetings
    return None
```

`meetings` is a list of half-open `(start, end)` pairs, `greedy` is any function that returns the chosen meetings, and `brute` returns the true best count. `find_counterexample(max_meetings, brute_force)` returns `None`, while a version that sorts by start finds a failing input almost immediately.

## Cost

| Part | Time | Space | Why |
|---|---|---|---|
| Earliest end first | O(n log n) | O(n) | Sorting dominates, then one pass |
| Brute force check | O(2ⁿ · n) | O(n) | Every subset is tried, so use it only on tiny inputs |
| Random testing | trials × brute force | O(n) | Small inputs keep each trial fast |

Most greedy solutions cost the same as their sort. If a greedy idea needs something slower than O(n log n), check whether it is really greedy or a search in disguise.

## Mistakes to watch for

- Trusting a rule because it passes the given examples. Try to break it with three or four items first.
- Sorting by the wrong key. For the most non-overlapping meetings, sorting by start or by length gives wrong answers, as the counterexamples show.
- Mixing up whether touching intervals clash. `start >= last_end` is right for half-open intervals and wrong for closed ones.
- Reusing a proof from a similar problem. The ratio rule is optimal when you can take fractions and fails when items must be whole.
- Ignoring ties in the sort key. A proof usually works for any tie order, but check that it does before relying on it.

## Variations

- Running the shortest job first to minimize the total finish time, proved with the neighbor swap above.
- The fewest points that touch every interval, by sorting on end and placing a point at the end of each interval that is not yet touched.
- Filling a bag with fractions of items by best value per weight.
- Building an optimal prefix code (Huffman coding) by repeatedly merging the two least frequent symbols, using a heap.
- Ordering tasks by deadline to minimize the worst lateness.
- When every greedy rule you try has a counterexample, the problem usually needs dynamic programming or search.
