# Linked lists

[Back to the guide](README.md)

A linked list is a chain of nodes where each node holds a value and a pointer to the next node. Almost every list task is a few pointer moves done in the right order. Once you know the standard moves (a dummy head, in-place reversal, fast and slow runners, merging, and walking two lists together), most list problems take O(n) time and O(1) extra space.

## How it works

A node only knows its successor. Writing `a.next = b` reroutes the chain at `a`, and any node that nothing points to anymore is gone for good. The one rule behind every technique on this page is to save the pointer you still need before you overwrite it.

### Dummy head

Many edits change the head itself, for example deleting the first node or inserting before it. If you put a fake node in front of the real head, every real node has a predecessor. Deleting a node is then always `prev.next = prev.next.next`, with no special case for the first node. When you finish, the real head is `dummy.next`, even if the original head was deleted.

![Dummy head removing nodes with value 2](images/07-linked-lists-1.svg)

Notice that `prev` only moves forward when it keeps the next node. After a deletion, `prev.next` is a new node that has not been checked yet, so `prev` must stay put.

### Reversing in place

Walk the list with three pointers. `prev` is the head of the part you have already reversed, `curr` is the head of the part you have not touched, and `nxt` is a temporary copy of `curr.next`. Each step saves `nxt`, points `curr` back at `prev`, and then moves both `prev` and `curr` one node forward. The invariant is that the nodes behind `curr` form a correct reversed list starting at `prev`. When `curr` becomes `None`, every node is behind it, so `prev` is the new head. The worked example below steps through this.

### Fast and slow runners

Start two pointers at the head. `slow` moves one node per step and `fast` moves two. When `fast` reaches the end, `slow` has gone half as far, so it sits at the middle. With an even number of nodes, the loop below stops with `slow` on the second of the two middle nodes.

If the list has a cycle, `fast` never reaches the end. Once both pointers are inside the cycle, `fast` gains exactly one node on `slow` per step. The gap shrinks by one each step, so it reaches zero and they meet. `fast` cannot jump over `slow`, because a gap that shrinks by exactly one must pass through zero.

To find where the cycle starts, let `a` be the distance from the head to the cycle start, `b` the distance from the cycle start to the meeting point, and `c` the cycle length. At the meeting, `slow` has walked `a + b` and `fast` has walked twice that. The extra `a + b` that `fast` walked is a whole number of laps, so `a + b` is a multiple of `c`. That means walking `a` more steps from the meeting point lands exactly on the cycle start. Put one pointer back at the head, move both one step at a time, and they meet at the start.

![Fast and slow runners finding the middle and a cycle](images/07-linked-lists-2.svg)

### Merging two sorted lists

Keep a `tail` pointer at the end of the merged list, starting at a dummy node. Compare the two current heads, attach the smaller one to `tail`, and advance that list and `tail`. The smaller head is the smallest value left anywhere, because each list is sorted, so attaching it keeps the merged list sorted. When one list runs out, the rest of the other list is already sorted and larger than everything merged so far, so you attach it in one move.

![Merging two sorted lists partway through](images/07-linked-lists-3.svg)

### Walking two lists with a carried value

Some tasks walk two lists side by side and pass a value from each position to the next. A good example is subtracting two numbers whose digits are stored ones digit first, assuming the first number is at least as large as the second. At each position you compute `a - b - borrow`. If that is negative, you add 10 to get the digit and carry a borrow of 1 into the next position.

![Subtraction with borrow across two lists](images/07-linked-lists-4.svg)

Three details make this loop correct. The loop runs while either list still has nodes, because the lists can have different lengths. A missing node counts as 0, which is what an absent digit means. Finally, the result can end with zero nodes (such as 100 minus 99 giving 1, 0, 0 stored ones first), and those are leading zeros of the real number, so you strip them while keeping at least one node.

## Worked example

Reverse the list `4 -> 8 -> 1`.

![Reversing 4, 8, 1 step by step](images/07-linked-lists-5.svg)

| Step | Save `nxt` | Rewire | `prev` after | `curr` after |
|---|---|---|---|---|
| start | | | None | 4 |
| 1 | 8 | `4.next = None` | 4 | 8 |
| 2 | 1 | `8.next = 4` | 8 | 1 |
| 3 | None | `1.next = 8` | 1 | None |

After step 3, `curr` is `None`, so the loop stops and returns `prev`, which is `1 -> 8 -> 4`. If you skipped saving `nxt` in step 1, setting `4.next = None` would leave no way to reach 8.

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def remove_value(head, target):
    dummy = ListNode(0, head)
    prev = dummy
    while prev.next:
        if prev.next.val == target:
            prev.next = prev.next.next
        else:
            prev = prev.next
    return dummy.next


def reverse(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


def middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def cycle_start(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            slow = head
            while slow is not fast:
                slow = slow.next
                fast = fast.next
            return slow
    return None


def merge(a, b):
    dummy = tail = ListNode()
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next


def subtract(a, b):
    dummy = tail = ListNode()
    borrow = 0
    while a or b:
        d = (a.val if a else 0) - (b.val if b else 0) - borrow
        borrow = 1 if d < 0 else 0
        tail.next = ListNode(d + 10 * borrow)
        tail = tail.next
        a = a.next if a else None
        b = b.next if b else None
    head = reverse(dummy.next)
    while head.next and head.val == 0:
        head = head.next
    return reverse(head)
```

`head`, `a` and `b` are the first nodes of lists, and `target` is the value to delete. `subtract` expects digits stored ones first, with `a` at least as large as `b`.

## Cost

| Operation | Time | Extra space | Why |
|---|---|---|---|
| Remove, reverse, middle, cycle | O(n) | O(1) | One pass with a fixed number of pointers |
| Merge | O(n + m) | O(1) | Each node is attached once, and no node is copied |
| Subtract | O(n + m) | O(n + m) | One pass, but the result is a new list |

A recursive reversal also takes O(n) time, but it uses O(n) call stack, which can fail on long lists in Python.

## Mistakes to watch for

- Writing `curr.next = prev` before saving `curr.next`. The rest of the list becomes unreachable.
- Checking `fast.next.next` without first checking `fast` and `fast.next`. Use `while fast and fast.next` so you never read `.next` of `None`.
- Returning the original `head` after edits that may have deleted it. Return `dummy.next` instead.
- Moving `prev` forward right after a deletion. The new `prev.next` has not been checked yet, so two matches in a row would leave one behind.
- Forgetting the leftover carry or borrow at the end, or leaving leading zero nodes in a numeric result.

## Variations

- Reverse only the nodes between positions `i` and `j`. Walk a dummy-based `prev` to the node before `i`, then reverse `j - i + 1` nodes and reconnect both ends.
- Reverse the list in groups of `k` nodes.
- Check whether a list reads the same both ways by finding the middle, reversing the second half, and comparing the halves.
- Remove the `n`th node from the end with two pointers that start `n` nodes apart.
- Find where two lists join by walking both and switching each pointer to the other list's head when it reaches the end.
- Multiply a number stored as a list by a single digit, carrying the overflow into the next node.
