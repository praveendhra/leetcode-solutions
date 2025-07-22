"""
136. Single Number
https://leetcode.com/problems/single-number/

Difficulty: Easy
Approach: XOR all numbers - pairs cancel out
Time: O(n) | Space: O(1)
"""

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        res = 0
        for n in nums:
            res ^= n
        return res
