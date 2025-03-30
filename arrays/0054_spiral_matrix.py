"""
54. Spiral Matrix
https://leetcode.com/problems/spiral-matrix/

Difficulty: Medium
Approach: Layer-by-layer traversal with boundaries
Time: O(m*n) | Space: O(1)
"""

class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        res = []
        while matrix:
            res += matrix.pop(0)
            matrix = list(zip(*matrix))[::-1]
        return res
