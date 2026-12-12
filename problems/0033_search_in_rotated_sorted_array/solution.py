"""33. Search in Rotated Sorted Array
https://leetcode.com/problems/search-in-rotated-sorted-array/
"""

from typing import List, Optional


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # for this qustion we shuold bascially search in there
        # in a way that maybe store things inside of there
        # find mid. 
        # work out which half is osrted
        # if target is inside htat sorted halfs range, search there, otherwise
        #   search the other half
        # repeat on teh half you kept 


        left, right = 0, len(nums)-1
        
        while left <= right:
            mid = (left+right) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < nums[right]:          # right half is sorted
                if nums[mid] < target <=nums[right] :                          # is target between the right half's ends?
                    left = mid + 1
                else:
                    right = mid - 1
            else:                                # left half is sorted
                if nums[left] <= target < nums[mid]:                          # is target between the left half's ends?
                    right = mid - 1
                else:
                    left = mid + 1


        return -1


