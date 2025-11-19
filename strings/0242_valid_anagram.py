"""
242. Valid Anagram
https://leetcode.com/problems/valid-anagram/

Difficulty: Easy
Approach: Character frequency counting
Time: O(n) | Space: O(1)
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)
