"""
14. Longest Common Prefix
https://leetcode.com/problems/longest-common-prefix/

Difficulty: Easy
Approach: Vertical scanning character by character
Time: O(S) | Space: O(1)
"""

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs: return ""
        for i, c in enumerate(strs[0]):
            for s in strs[1:]:
                if i >= len(s) or s[i] != c:
                    return strs[0][:i]
        return strs[0]
