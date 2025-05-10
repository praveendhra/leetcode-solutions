"""
78. Subsets
https://leetcode.com/problems/subsets/

Difficulty: Medium
Approach: Backtracking or iterative bit manipulation
Time: O(2^n) | Space: O(n)
"""

class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = []
        def bt(start, path):
            res.append(path[:])
            for i in range(start, len(nums)):
                path.append(nums[i])
                bt(i + 1, path)
                path.pop()
        bt(0, [])
        return res
