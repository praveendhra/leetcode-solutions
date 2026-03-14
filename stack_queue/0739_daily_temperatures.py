"""
739. Daily Temperatures
https://leetcode.com/problems/daily-temperatures/

Difficulty: Medium
Approach: Monotonic decreasing stack
Time: O(n) | Space: O(n)
"""

class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        res = [0] * len(temperatures)
        stack = []
        for i, t in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < t:
                j = stack.pop()
                res[j] = i - j
            stack.append(i)
        return res
