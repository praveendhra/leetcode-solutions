"""
26. Remove Duplicates from Sorted Array
https://leetcode.com/problems/remove-duplicates-from-sorted-array/

Difficulty: Easy
Approach: Two pointers - slow/fast
Time: O(n) | Space: O(1)
"""

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if not nums: return 0
        slow = 0
        for fast in range(1, len(nums)):
            if nums[fast] != nums[slow]:
                slow += 1
                nums[slow] = nums[fast]
        return slow + 1
