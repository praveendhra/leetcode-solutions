"""
20. Valid Parentheses
https://leetcode.com/problems/valid-parentheses/

Difficulty: Easy
Approach: Stack to match brackets
Time: O(n) | Space: O(n)
"""

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {')': '(', ']': '[', '}': '{'}
        for c in s:
            if c in pairs:
                if not stack or stack[-1] != pairs[c]:
                    return False
                stack.pop()
            else:
                stack.append(c)
        return not stack
