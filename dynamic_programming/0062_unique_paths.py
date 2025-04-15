"""
62. Unique Paths
https://leetcode.com/problems/unique-paths/

Difficulty: Medium
Approach: DP grid or math combinatorics
Time: O(m*n) | Space: O(n)
"""

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [1] * n
        for _ in range(1, m):
            for j in range(1, n):
                dp[j] += dp[j - 1]
        return dp[-1]
