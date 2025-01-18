"""
17. Letter Combinations of a Phone Number
https://leetcode.com/problems/letter-combinations-of-a-phone-number/

Difficulty: Medium
Approach: Backtracking with phone digit map
Time: O(4^n) | Space: O(n)
"""

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits: return []
        phone = {"2":"abc","3":"def","4":"ghi","5":"jkl",
                 "6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
        res = []
        def backtrack(i, cur):
            if i == len(digits):
                res.append(cur)
                return
            for c in phone[digits[i]]:
                backtrack(i + 1, cur + c)
        backtrack(0, "")
        return res
