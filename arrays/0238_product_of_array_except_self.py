"""
238. Product of Array Except Self
https://leetcode.com/problems/product-of-array-except-self/

Difficulty: Medium
Approach: Prefix and suffix products
Time: O(n) | Space: O(1)
"""

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = [1] * n
        prefix = 1
        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]
        suffix = 1
        for i in range(n - 1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]
        return res
