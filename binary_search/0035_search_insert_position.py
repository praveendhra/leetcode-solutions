"""
35. Search Insert Position
https://leetcode.com/problems/search-insert-position/

Difficulty: Easy
Approach: Standard binary search for insert position
Time: O(log n) | Space: O(1)
"""

class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        l, r = 0, len(nums)
        while l < r:
            m = (l + r) // 2
            if nums[m] < target: l = m + 1
            else: r = m
        return l
