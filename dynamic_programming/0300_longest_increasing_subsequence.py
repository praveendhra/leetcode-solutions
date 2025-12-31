"""
300. Longest Increasing Subsequence
https://leetcode.com/problems/longest-increasing-subsequence/

Difficulty: Medium
Approach: DP with binary search (patience sorting)
Time: O(n log n) | Space: O(n)
"""

import bisect
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        tails = []
        for n in nums:
            pos = bisect.bisect_left(tails, n)
            if pos == len(tails):
                tails.append(n)
            else:
                tails[pos] = n
        return len(tails)
