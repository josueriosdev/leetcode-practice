# Bit Manipulation

[Back to the guide](README.md)

Bit manipulation treats an integer as a row of 0s and 1s and works on those bits directly with operators like AND, OR, XOR, and shifts. It lets you store a small set in one integer, test or change a single flag in constant time, and solve some counting problems by looking at each bit position on its own. Python makes most of this easy, with one twist around negative numbers.

## How it works

### Binary basics

Each bit position is worth a power of two. Bit 0 (the rightmost) is worth 1, bit 1 is worth 2, bit 2 is worth 4, and in general bit `k` is worth `2 ** k`. A number's value is the sum of the positions holding a 1.

![The number 13 written as bits with place values](images/20-bit-manipulation-1.svg)

In Python, `bin(13)` gives `'0b1101'`, `format(13, "08b")` gives `'00001101'`, and `int("1101", 2)` gives `13`. Python 3.10 and later also has `(13).bit_count()`, which returns the number of 1 bits, here 3.

### AND, OR, XOR

These operators work on each bit position separately. Bit `k` of the result depends only on bit `k` of the two inputs, with no carrying between positions.

![AND, OR, and XOR of 12 and 10](images/20-bit-manipulation-2.svg)

- `a & b` keeps a 1 only where both have a 1. Use it to test or keep selected bits.
- `a | b` puts a 1 wherever either has a 1. Use it to turn bits on.
- `a ^ b` puts a 1 where the bits differ. Use it to flip bits or to find where two numbers differ.

XOR has properties worth memorizing. `x ^ 0 == x`, `x ^ x == 0`, and order does not matter. So XORing the same value in twice cancels it out, and `a ^ b ^ a == b`.

`~x` flips every bit. In Python, `~x` equals `-x - 1`, for reasons explained below.

### Shifts

`x << k` moves every bit `k` places left and fills with 0s, which multiplies by `2 ** k`. `x >> k` moves every bit `k` places right and drops the bits that fall off, which is floor division by `2 ** k`.

![Shifting 5 left and right by one](images/20-bit-manipulation-4.svg)

### Masks

A mask is a number with 1s exactly at the positions you care about. `1 << k` is the mask for bit `k` alone. With it, every single-bit operation is one line.

![Testing, setting, clearing, and toggling bits of 13 with masks](images/20-bit-manipulation-3.svg)

| Goal | Expression | Why it works |
| --- | --- | --- |
| test bit k | `(x >> k) & 1` | moves bit k to position 0, then keeps only that bit |
| set bit k | `x \| (1 << k)` | OR with 1 forces a 1, OR with 0 changes nothing |
| clear bit k | `x & ~(1 << k)` | the inverted mask has a 0 only at k, and AND with 0 forces a 0 |
| toggle bit k | `x ^ (1 << k)` | XOR with 1 flips, XOR with 0 changes nothing |
| drop the lowest 1 | `x & (x - 1)` | subtracting 1 turns the lowest 1 into 0 and the 0s below it into 1s, so AND clears exactly that bit |
| keep only the lowest 1 | `x & -x` | `-x` is `~x + 1`, which matches `x` only at the lowest 1 |

For example, 12 is `1100` and 11 is `1011`, so `12 & 11` is `1000`, which is 8. The lowest 1 is gone. Repeating `x &= x - 1` until `x` is 0 counts the 1 bits in as many steps as there are 1s.

A mask can also stand for a set. Bit `i` set means item `i` is in the set. Union is `|`, intersection is `&`, and adding item `i` is `s | (1 << i)`. A set of up to about 20 items fits in one integer that you can use as a dictionary key or a DP state.

### Counting bits per position

Because AND, OR, and XOR never carry between positions, many questions about a list of numbers split into 32 (or however many) independent questions, one per bit. For each position `k`, count how many numbers have bit `k` set with `sum((x >> k) & 1 for x in nums)`. That count is often all you need about that position. You can then combine the per-position answers, either by adding up contributions or by rebuilding a number bit by bit with `result |= 1 << k`.

This turns an O(n²) look at every pair into O(32 × n). The worked example shows it.

### Python integers and negative numbers

Python integers have no fixed width. They grow as large as needed, so `1 << 100` is fine and there is no overflow. For negative numbers, Python behaves as if they were written in two's complement with infinitely many leading 1s.

![Two's complement of 6 and how Python stores negative numbers](images/20-bit-manipulation-6.svg)

In two's complement, `-x` is `~x + 1`. That is why `~x == -x - 1`. This has a few consequences in Python.

- `bin(-6)` is `'-0b110'`. It shows a minus sign and the magnitude, not the actual bit pattern.
- `-6 >> 1` is `-3`, because the infinite leading 1s shift in from the left. `-1 >> 1` stays `-1` forever.
- `-6 & 0xFF` is `250`. AND with a mask of 1s cuts the infinite pattern down to that many bits, which is how you get the bits a fixed-width language would store.

To imitate 32-bit integers, mask with `0xFFFFFFFF` after each operation. To read the result back as a signed number, check bit 31. If it is set, subtract `1 << 32`.

## Worked example

For the list `[9, 5, 12, 6]`, find the total number of differing bits over all pairs. Comparing every pair works, but per-position counting is faster.

Write the numbers in binary as 9 = `1001`, 5 = `0101`, 12 = `1100`, 6 = `0110`. At a given bit position, a pair differs exactly when one number has a 1 and the other a 0. If `ones` numbers have a 1 there and `zeros = n - ones` have a 0, then that position contributes `ones × zeros` differing pairs.

![Per-position counts of 1 bits and each position's contribution](images/20-bit-manipulation-5.svg)

| Bit | Numbers with a 1 | ones | zeros | ones × zeros |
| --- | --- | --- | --- | --- |
| 0 | 9, 5 | 2 | 2 | 4 |
| 1 | 6 | 1 | 3 | 3 |
| 2 | 5, 12, 6 | 3 | 1 | 3 |
| 3 | 9, 12 | 2 | 2 | 4 |

The total is 4 + 3 + 3 + 4 = 14. To check, the six pairs are 9 and 5 (`1100`, 2 bits), 9 and 12 (`0101`, 2), 9 and 6 (`1111`, 4), 5 and 12 (`1001`, 2), 5 and 6 (`0011`, 2), and 12 and 6 (`1010`, 2), which also sum to 14. The pairwise way needs about n² / 2 XORs, while the per-position way needs only 32 passes over the list.

## Code

```python
def bit_is_set(x, k):
    return (x >> k) & 1 == 1


def set_bit(x, k):
    return x | (1 << k)


def clear_bit(x, k):
    return x & ~(1 << k)


def toggle_bit(x, k):
    return x ^ (1 << k)


def count_ones(x):
    count = 0
    while x:
        x &= x - 1
        count += 1
    return count


def total_pair_differences(nums, width=32):
    total = 0
    for k in range(width):
        ones = sum((x >> k) & 1 for x in nums)
        total += ones * (len(nums) - ones)
    return total


def to_signed(x, width=32):
    x &= (1 << width) - 1
    return x - (1 << width) if x >> (width - 1) else x


print(bit_is_set(13, 2), set_bit(13, 1), clear_bit(13, 2), toggle_bit(13, 0))
print(count_ones(13), total_pair_differences([9, 5, 12, 6]))
print(to_signed(0xFFFFFFFA), (-6) & 0xFF)
```

`x` is an integer, `k` is a bit index counted from 0 at the right, `width` is the number of bits to treat as the integer size, and `nums` is a list of non-negative integers (mask negatives first with `x & 0xFFFFFFFF`).

`count_ones` only works for non-negative `x`, since a negative number has infinitely many 1s in Python. For a negative value, call it on `x & 0xFFFFFFFF`.

## Cost

Each operator (`&`, `|`, `^`, `~`, `<<`, `>>`) is O(1) for numbers that fit in a machine word, which covers everything up to 64 bits. Python's big integers make these O(number of bits) for huge values, but that rarely matters in practice.

`count_ones` loops once per 1 bit, so it is O(number of 1 bits), at most O(width). `total_pair_differences` is O(width × n) time, since it makes one pass over the list per bit position, and O(1) extra space. The pairwise alternative is O(n²).

## Mistakes to watch for

- Assuming shifts bind tighter than arithmetic. In Python, `1 << n - 1` means `1 << (n - 1)`, and `x >> 1 + 1` means `x >> 2`. Add parentheses whenever you mix them.
- Using `~` as logical not. `~1` is `-2` and `~True` is also `-2`. Use `not` for booleans, or `x ^ 1` to flip a single 0/1 value.
- Writing `while x: x >>= 1` when `x` might be negative. `-1 >> 1` is still `-1`, so the loop never ends. Mask to a fixed width first.
- Reading `bin(-6)` as a bit pattern. It prints a minus sign and the magnitude. Use `format(-6 & 0xFF, "08b")` to see the actual bits.
- Building a 32-bit answer bit by bit and forgetting that bit 31 means negative. Convert with `to_signed` before returning.

## Variations

- Check whether `x` is a power of two with `x > 0 and x & (x - 1) == 0`, since powers of two have exactly one 1.
- Swap two values without a temporary variable by XORing them into each other three times, which works because pairs cancel.
- Iterate over all sub-masks of a mask `m` with `sub = m` then `sub = (sub - 1) & m` until it reaches 0.
- Use per-position counts to answer questions like "which bits are set in the majority of numbers" or "what is the sum of XORs over all pairs".
- Bitmask DP stores which items are already used as one integer in the state, for problems with up to about 20 items.
- Gray code, where consecutive numbers differ in one bit, is `i ^ (i >> 1)`.
