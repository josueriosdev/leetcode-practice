"""49. Group Anagrams
https://leetcode.com/problems/group-anagrams/
"""

from typing import Any
from typing import List, Optional
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # if youre given an input of this essentaill 
        # we can classify them by key being the words letter frequency. then 

        seen = defaultdict(list)
        # with a default dict ytoure able to acutally instead just append directly essentialyl this creates a key : []

        # now go throuhg each word 
        for word in strs:
            
            # key
            key = [0] * 26
            for char in word:
                key[ord(char) - ord('a')] += 1
            
            seen[tuple(key)].append(word)

        
        return list(seen.values())