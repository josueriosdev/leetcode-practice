"""3. Longest Substring Without Repeating Characters
https://leetcode.com/problems/longest-substring-without-repeating-characters/
"""

from typing import List, Optional


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # for finding the string with the longest theres one thing that we should keep track of though
        # we shuld use a sliding window aproach and utilizing a set 

        seen = set()

        left = 0
        right = 0
        count = 0
        while right < len(s):
            # see if this is in the set or not
            if s[right] in seen:
                while left < right and s[right] in seen:
                    seen.remove(s[left])
                    left += 1
            seen.add(s[right])
            count = max(count, len(seen))
            right += 1
        return count
            
            

        