"""
338. Counting Bits
https://leetcode.com/problems/counting-bits/

Difficulty: Easy
Approach: DP using i >> 1 relationship
Time: O(n) | Space: O(n)
"""

class Solution:
    def countBits(self, n: int) -> list[int]:
        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            dp[i] = dp[i >> 1] + (i & 1)
        return dp
