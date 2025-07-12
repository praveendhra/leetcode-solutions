"""
125. Valid Palindrome
https://leetcode.com/problems/valid-palindrome/

Difficulty: Easy
Approach: Two pointers skipping non-alphanumeric
Time: O(n) | Space: O(1)
"""

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join(c.lower() for c in s if c.isalnum())
        return s == s[::-1]
