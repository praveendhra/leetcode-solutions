"""
11. Container With Most Water
https://leetcode.com/problems/container-with-most-water/

Difficulty: Medium
Approach: Two pointers moving inward
Time: O(n) | Space: O(1)
"""

class Solution:
    def maxArea(self, height: list[int]) -> int:
        l, r, res = 0, len(height) - 1, 0
        while l < r:
            res = max(res, min(height[l], height[r]) * (r - l))
            if height[l] < height[r]: l += 1
            else: r -= 1
        return res
