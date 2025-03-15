"""
42. Trapping Rain Water
https://leetcode.com/problems/trapping-rain-water/

Difficulty: Hard
Approach: Two pointers tracking left/right max
Time: O(n) | Space: O(1)
"""

class Solution:
    def trap(self, height: list[int]) -> int:
        l, r = 0, len(height) - 1
        lmax = rmax = water = 0
        while l < r:
            if height[l] < height[r]:
                if height[l] >= lmax: lmax = height[l]
                else: water += lmax - height[l]
                l += 1
            else:
                if height[r] >= rmax: rmax = height[r]
                else: water += rmax - height[r]
                r -= 1
        return water
