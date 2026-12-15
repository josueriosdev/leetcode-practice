"""198. House Robber
https://leetcode.com/problems/house-robber/
"""

from typing import Any
from typing import List, Optional


class Solution:
    def rob(self, nums: list[int]) -> int:
        # keeping a cache of the houses
        # [2,7,9,3,1]
        # [0,0,0,0,0]
        # [2,0,0,0,0]
        # [2,7,0,0,0]
        # [2,7,11,0,0]

        cache: list[Any] = [0]* len(nums) 
        highest = 0
        
        for i in range(2):
            if i < len(nums):
                cache[i] = nums[i]
                highest = max(highest, nums[i])

        if len(nums) > 2:
            cache[2] = nums[0] + nums[2]
            highest = max(highest, cache[2])

        for i in range(3, len(nums)):
            
            cache[i] = max(nums[i] + cache[i-2],nums[i] + cache[i-3])
            highest = max(highest, cache[i])
        return highest
