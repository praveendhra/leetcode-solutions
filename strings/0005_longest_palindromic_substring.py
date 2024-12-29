"""
5. Longest Palindromic Substring
https://leetcode.com/problems/longest-palindromic-substring/

Difficulty: Medium
Approach: Expand from center
Time: O(n²) | Space: O(1)
"""

class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        for i in range(len(s)):
            for l, r in [(i, i), (i, i + 1)]:
                while l >= 0 and r < len(s) and s[l] == s[r]:
                    if r - l + 1 > len(res):
                        res = s[l:r + 1]
                    l -= 1; r += 1
        return res
