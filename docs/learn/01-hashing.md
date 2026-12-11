# Hashing

[Back to the guide](README.md)

A hash map (Python `dict`) or hash set (`set`) answers "have I seen this before, and what did I store with it?" in constant time on average. That turns any algorithm that rescans the input to find a matching item from O(n^2) into O(n). You pay for it with O(n) extra memory.

## How it works

A hash map keeps an array of buckets. To store a key, it runs the key through a hash function, which turns it into a large integer, and takes that number modulo the number of buckets. The result says which bucket holds the key and its value. To look the key up later, it repeats the same calculation and checks that one bucket. It never walks through the other keys, so the time does not depend on how many keys are stored.

![Keys hashed into buckets](images/01-hashing-1.svg)

Two different keys can land in the same bucket. Python handles that for you by probing other slots, and it grows the bucket array when it gets too full. Collisions stay rare, so lookups, inserts and deletes are O(1) on average. Keys must be hashable, which means immutable. Use a tuple, a string or a `frozenset` as a key, never a list.

Most hashing solutions use the map in one of three ways.

- For lookup, store each item as you pass it, so a later item can ask in O(1) whether its partner already appeared. A set is enough when you only need yes or no. Use a dict when you also need where it was or how many times.
- For counting, map each item to how many times it appears. `collections.Counter` does this in one call.
- For grouping, compute a key for each item that is the same for every item that belongs together, then append the item to the list stored under that key. Choosing the key is the real work. It must be equal for items in the same group and different for items in different groups.

![Counting and grouping with a dict](images/01-hashing-3.svg)

## Worked example

Find two positions in `[4, 7, 1, 6, 3]` whose values add up to 10.

The slow way checks every pair, which is O(n^2). The hashing way walks the list once. For each value `x`, the partner it needs is `10 - x`. If that partner was already seen, we are done. If not, store `x` with its index so a later value can find it.

![Each step checks the map, then stores the current value](images/01-hashing-2.svg)

| step | x | need | in seen? | seen after the step |
|---|---|---|---|---|
| 0 | 4 | 6 | no | {4: 0} |
| 1 | 7 | 3 | no | {4: 0, 7: 1} |
| 2 | 1 | 9 | no | {4: 0, 7: 1, 1: 2} |
| 3 | 6 | 4 | yes, at 0 | stop, answer (0, 3) |

This is correct because every pair is checked exactly once, at the moment its second element is reached. When we stand on index 3, the map holds every earlier value, so the pair (0, 3) cannot be missed. Checking before storing also stops a value from pairing with itself. With a target of 8, the 4 at index 0 does not match itself because it is not in the map yet when we ask.

## Code

```python
from collections import defaultdict


def find_pair(nums, target):
    seen = {}                          # value -> index where it appeared
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:               # look before you store
            return seen[need], i
        seen[x] = i
    return None


def count(items):
    counts = defaultdict(int)          # collections.Counter(items) does the same
    for x in items:
        counts[x] += 1
    return counts


def group_by(items, key):
    groups = defaultdict(list)
    for x in items:
        groups[key(x)].append(x)
    return groups
```

`key` is any function that maps an item to the label of its group, for example `lambda w: w[0]` to group words by their first letter.

## Cost

Each function makes one pass over the input, and every dict operation inside it is O(1) on average, so the time is O(n). In the worst case every item is distinct and all of them end up in the map, so the space is O(n). If building a key costs more than O(1), such as sorting a string of length k to make the key, multiply by that cost.

## Mistakes to watch for

- Storing the current item before checking for its partner. Then an item can match itself, as in pairing 5 with itself for a target of 10.
- Using a mutable key. A list cannot be a dict key. Convert it with `tuple(...)` first.
- Reading a missing key with `d[k]` on a plain dict, which raises `KeyError`. Use `d.get(k, 0)`, `defaultdict` or `Counter`.
- Overwriting a stored index when the problem needs the first occurrence. Use `d.setdefault(x, i)` to keep the earliest one.
- Picking a grouping key that is too loose or too strict. Test it by hand on two items that should match and two that should not.

## Variations

- A set is all you need to detect duplicates or to test membership.
- Count with one `Counter`, then compare two counters with `==` to check whether two collections hold the same items.
- Key on a tuple of features, such as `(len(w), w[0])`, when one feature alone does not separate the groups.
- Store the last index instead of the first when the latest occurrence matters, for example for "how far back was this value seen?"
