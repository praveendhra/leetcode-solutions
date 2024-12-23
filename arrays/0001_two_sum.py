"""
1. Two Sum
https://leetcode.com/problems/two-sum/

Difficulty: Easy
Approach: HashMap - store complement while iterating
Time: O(n) | Space: O(n)
"""

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, n in enumerate(nums):
            if target - n in seen:
                return [seen[target - n], i]
            seen[n] = i
        return []
