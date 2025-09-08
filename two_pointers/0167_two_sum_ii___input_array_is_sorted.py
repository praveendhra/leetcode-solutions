"""
167. Two Sum II - Input Array Is Sorted
https://leetcode.com/problems/two-sum-ii---input-array-is-sorted/

Difficulty: Medium
Approach: Two pointers from both ends
Time: O(n) | Space: O(1)
"""

class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        l, r = 0, len(numbers) - 1
        while l < r:
            s = numbers[l] + numbers[r]
            if s == target: return [l + 1, r + 1]
            elif s < target: l += 1
            else: r -= 1
