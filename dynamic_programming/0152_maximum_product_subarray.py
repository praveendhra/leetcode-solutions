"""
152. Maximum Product Subarray
https://leetcode.com/problems/maximum-product-subarray/

Difficulty: Medium
Approach: Track both min and max products
Time: O(n) | Space: O(1)
"""

class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        res = cur_max = cur_min = nums[0]
        for n in nums[1:]:
            candidates = (n, n * cur_max, n * cur_min)
            cur_max, cur_min = max(candidates), min(candidates)
            res = max(res, cur_max)
        return res
