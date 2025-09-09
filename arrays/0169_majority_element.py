"""
169. Majority Element
https://leetcode.com/problems/majority-element/

Difficulty: Easy
Approach: Boyer-Moore voting algorithm
Time: O(n) | Space: O(1)
"""

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = 0
        candidate = None
        for n in nums:
            if count == 0:
                candidate = n
            count += 1 if n == candidate else -1
        return candidate
