# 198. House Robber

## 2026-12-15

**Main DSA:** Dynamic programming with a cache (bottom-up).

**My approach:** I keep the best total ending at each house in a cache. I fill the first two entries directly, when they exist, and handle the third entry separately. For the remaining houses, I compare the totals from two and three positions back and add the current amount, avoiding the adjacent house. I keep track of the highest total and return it.

**What I used:** A list with one entry per house, guarded starting cases, a loop starting at index 3, `max`, and a `highest` variable.

**Key code:**
```python
cache[i] = max(nums[i] + cache[i-2],nums[i] + cache[i-3])
highest = max(highest, cache[i])
```
```python
return highest
```

**Time and space:** O(n) time because I go through the houses once. O(n) space because I keep a cache entry for each position.

### Extra: how I got there

- I tried taking every other house. `[2,1,1,2]` showed why that fails: the first and last houses give 4, while either alternating pattern gives 3.
- I defined `cache[i]` as the best total if house `i` is the last house robbed. My trace for `[2,7,9,3,1]` was `[2,7,11,10,12]`.
- Bug in my first rule: `nums[i] + cache[i-2]` gave `[2,1,3,3]` for `[2,1,1,2]`, missing the total of 4.
- I asked where to go after my rule broke. We stayed with my cache definition and checked which earlier entries house 3 could legally use.
- I asked why `cache[3]` should be 4. House 3 cannot use house 2, so we compared `cache[0]` and `cache[1]` and added `nums[3]`.
- I asked whether we needed every earlier entry. We compared robbing houses 0 and 4 with robbing 0, 2, and 4. Adding house 2 could tie or improve the total because amounts cannot be negative.
- I got confused about the point of that comparison and asked to see the whole example again. The purpose was to identify earlier cache entries that another allowed entry could match or beat.
- I suggested comparing `i-2` and `i-1`. With my cache definition, `i-1` means the adjacent house was robbed, so adding the current house would be invalid.
- We traced the comparison of `i-2` and `i-3`: `[2,1,1,2]` gives `cache[3] = 4`, and `[2,7,9,3,1]` gives `cache[4] = 12`.
- I said to return the largest total. `[2,7,9,3]` gives `[2,7,11,10]`, so the last entry is not necessarily the answer.
- For `[5]` and `[5,1]`, the cache matches the input. At index 2, only `i-2` is an earlier valid index, so that entry needs separate setup.
- I asked what this way of thinking is called. It is dynamic programming: define what each saved result means and build later results from earlier valid results.
- I asked about the code structure and `range`. `range(2)` visits 0 and 1; `range(start, stop)` includes the start and excludes the stop.
- I asked for help adding the bounds check and preparing the third entry and loop. We guarded the first two assignments with `if i < len(nums)`, initialized index 2 only when it exists, and started the remaining loop at 3.
- My finished solution passed all 10 tests.
