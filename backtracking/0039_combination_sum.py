"""
39. Combination Sum
https://leetcode.com/problems/combination-sum/

Difficulty: Medium
Approach: Backtracking with reuse of elements
Time: O(N^(T/M)) | Space: O(T/M)
"""

class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []
        def bt(start, path, remain):
            if remain == 0:
                res.append(path[:])
                return
            for i in range(start, len(candidates)):
                if candidates[i] > remain: continue
                path.append(candidates[i])
                bt(i, path, remain - candidates[i])
                path.pop()
        bt(0, [], target)
        return res
