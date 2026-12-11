"""56. Merge Intervals
https://leetcode.com/problems/merge-intervals/
"""

from typing import List, Optional


class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key = lambda x: x[0]) # sroted now 
        merged = [intervals[0].copy()]

        for start, end in intervals:
            if start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else: 
                merged.append([start, end])

        return merged
