"""
49. Group Anagrams
https://leetcode.com/problems/group-anagrams/

Difficulty: Medium
Approach: Sort each string as key for grouping
Time: O(NK log K) | Space: O(NK)
"""

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}
        for s in strs:
            key = ''.join(sorted(s))
            groups.setdefault(key, []).append(s)
        return list(groups.values())
