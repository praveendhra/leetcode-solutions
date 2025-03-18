"""
46. Permutations
https://leetcode.com/problems/permutations/

Difficulty: Medium
Approach: Backtracking - swap elements
Time: O(n!) | Space: O(n)
"""

class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = []
        def bt(path, remaining):
            if not remaining:
                res.append(path)
                return
            for i, n in enumerate(remaining):
                bt(path + [n], remaining[:i] + remaining[i+1:])
        bt([], nums)
        return res
