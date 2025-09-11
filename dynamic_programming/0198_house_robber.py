"""
198. House Robber
https://leetcode.com/problems/house-robber/

Difficulty: Medium
Approach: DP - rob or skip each house
Time: O(n) | Space: O(1)
"""

class Solution:
    def rob(self, nums: list[int]) -> int:
        prev2 = prev1 = 0
        for n in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + n)
        return prev1
