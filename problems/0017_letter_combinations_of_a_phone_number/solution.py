"""17. Letter Combinations of a Phone Number
https://leetcode.com/problems/letter-combinations-of-a-phone-number/
"""

from typing import List, Optional


class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        # this question is similar to a standard permutations question except
        # each of hte numbers should have a mapping do a certain lettters value
        # for this I think i will use a dicionary containg the number and its 
        # corresponding letters and from there then 

        # 234 
        # 2: abc 
        # 3: def
        # 4: ghi

        # create a dicionary 2: abc 3: def ...
        combos = []
        phone = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }         

        def dfs(pos,build):
            if len(build) == len(digits):
                combos.append(build)
                return
            for c in phone[digits[pos]]:
                dfs(pos+1, build+c)
            return 


        dfs(0,"")
        return combos



            
            
                        