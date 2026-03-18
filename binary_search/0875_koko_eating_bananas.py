"""
875. Koko Eating Bananas
https://leetcode.com/problems/koko-eating-bananas/

Difficulty: Medium
Approach: Binary search on eating speed
Time: O(n log m) | Space: O(1)
"""

import math
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l, r = 1, max(piles)
        while l < r:
            m = (l + r) // 2
            if sum(math.ceil(p / m) for p in piles) <= h:
                r = m
            else:
                l = m + 1
        return l
