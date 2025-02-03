"""
22. Generate Parentheses
https://leetcode.com/problems/generate-parentheses/

Difficulty: Medium
Approach: Backtracking - track open/close count
Time: O(4^n/sqrt(n)) | Space: O(n)
"""

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []
        def bt(cur, o, c):
            if len(cur) == 2 * n:
                res.append(cur); return
            if o < n: bt(cur + "(", o + 1, c)
            if c < o: bt(cur + ")", o, c + 1)
        bt("", 0, 0)
        return res
