"""
217. Contains Duplicate
https://leetcode.com/problems/contains-duplicate/

Difficulty: Easy
Approach: HashSet for O(1) lookup
Time: O(n) | Space: O(n)
"""

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return len(nums) != len(set(nums))
