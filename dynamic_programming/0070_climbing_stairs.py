"""
70. Climbing Stairs
https://leetcode.com/problems/climbing-stairs/

Difficulty: Easy
Approach: Fibonacci-style DP
Time: O(n) | Space: O(1)
"""

class Solution:
    def climbStairs(self, n: int) -> int:
        a, b = 1, 1
        for _ in range(n - 1):
            a, b = b, a + b
        return b
