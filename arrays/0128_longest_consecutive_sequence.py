"""
128. Longest Consecutive Sequence
https://leetcode.com/problems/longest-consecutive-sequence/

Difficulty: Medium
Approach: HashSet - only start counting from sequence start
Time: O(n) | Space: O(n)
"""

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        best = 0
        for n in s:
            if n - 1 not in s:
                cur = n
                while cur + 1 in s:
                    cur += 1
                best = max(best, cur - n + 1)
        return best
