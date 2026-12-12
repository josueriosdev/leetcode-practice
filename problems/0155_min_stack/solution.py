"""155. Min Stack
https://leetcode.com/problems/min-stack/
"""

from typing import Any
from typing import List, Optional


class MinStack:

    def __init__(self):
        # lets think to 1 a list that holds the minmum on any certain op
        self.stack_smallest = []
        self.stack = []
        
    def push(self, value: int) -> None:
        self.stack.append(value)
        if self.stack_smallest:
            value: int = min(self.stack_smallest[-1], value)
        self.stack_smallest.append(value)

    def pop(self) -> None:
        self.stack.pop()
        self.stack_smallest.pop()

    def top(self) -> int:
        return self.stack[-1] if self.stack else -1

    def getMin(self) -> int:
        return self.stack_smallest[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
