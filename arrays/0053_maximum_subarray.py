"""
53. Maximum Subarray
https://leetcode.com/problems/maximum-subarray/

Difficulty: Medium
Approach: Kadane's algorithm
Time: O(n) | Space: O(1)
"""

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        cur_sum = max_sum = nums[0]
        for n in nums[1:]:
            cur_sum = max(n, cur_sum + n)
            max_sum = max(max_sum, cur_sum)
        return max_sum
