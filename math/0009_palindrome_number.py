"""
9. Palindrome Number
https://leetcode.com/problems/palindrome-number/

Difficulty: Easy
Approach: Reverse half the number and compare
Time: O(log n) | Space: O(1)
"""

class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0: return False
        return str(x) == str(x)[::-1]
