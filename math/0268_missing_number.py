"""
268. Missing Number
https://leetcode.com/problems/missing-number/

Difficulty: Easy
Approach: Gauss sum formula or XOR
Time: O(n) | Space: O(1)
"""

class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        return n * (n + 1) // 2 - sum(nums)
