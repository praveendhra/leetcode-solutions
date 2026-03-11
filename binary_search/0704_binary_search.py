"""
704. Binary Search
https://leetcode.com/problems/binary-search/

Difficulty: Easy
Approach: Standard binary search
Time: O(log n) | Space: O(1)
"""

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        while l <= r:
            m = (l + r) // 2
            if nums[m] == target: return m
            elif nums[m] < target: l = m + 1
            else: r = m - 1
        return -1
