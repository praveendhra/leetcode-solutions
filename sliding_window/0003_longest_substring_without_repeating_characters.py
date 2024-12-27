"""
3. Longest Substring Without Repeating Characters
https://leetcode.com/problems/longest-substring-without-repeating-characters/

Difficulty: Medium
Approach: Sliding window with HashSet
Time: O(n) | Space: O(min(m,n))
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        left = res = 0
        for right, c in enumerate(s):
            if c in seen and seen[c] >= left:
                left = seen[c] + 1
            seen[c] = right
            res = max(res, right - left + 1)
        return res
