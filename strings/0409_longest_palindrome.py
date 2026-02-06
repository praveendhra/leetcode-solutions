"""
409. Longest Palindrome
https://leetcode.com/problems/longest-palindrome/

Difficulty: Easy
Approach: Count chars - use pairs + at most one odd
Time: O(n) | Space: O(1)
"""

class Solution:
    def longestPalindrome(self, s: str) -> int:
        from collections import Counter
        count = Counter(s)
        res = sum(v // 2 * 2 for v in count.values())
        return res + 1 if res < len(s) else res
