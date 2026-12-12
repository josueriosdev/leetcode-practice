"""347. Top K Frequent Elements
https://leetcode.com/problems/top-k-frequent-elements/
"""

from ast import Tuple
from typing import List, Optional
from collections import defaultdict
import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # for this question we shoudl use a heap, min heap in pyhthon
        # gives its minmum so we shoudl have it as negative 
        # we want the most frequent acutall we coudl use a heap
        # to basically have the (frequence, letter)
        
        # list of most frequent
        freq = defaultdict(int)
        h = [] # (frequncy, num)
        for num in nums:
            freq[num] += 1


        heap = []

        for key, value in freq.items():
            heapq.heappush(heap, (-value,key))

        retlist = []
        for _ in range(k):
            count, key = heapq.heappop(heap)
            
            retlist.append(key)


        return retlist
        




        

