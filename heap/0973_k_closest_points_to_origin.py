"""
973. K Closest Points to Origin
https://leetcode.com/problems/k-closest-points-to-origin/

Difficulty: Medium
Approach: Max heap of size k
Time: O(n log k) | Space: O(k)
"""

import heapq
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        return heapq.nsmallest(k, points, key=lambda p: p[0]**2 + p[1]**2)
