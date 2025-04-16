"""
66. Plus One
https://leetcode.com/problems/plus-one/

Difficulty: Easy
Approach: Handle carry from right to left
Time: O(n) | Space: O(1)
"""

class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits
