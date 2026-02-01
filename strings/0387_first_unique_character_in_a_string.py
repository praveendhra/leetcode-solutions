"""
387. First Unique Character in a String
https://leetcode.com/problems/first-unique-character-in-a-string/

Difficulty: Easy
Approach: Count frequencies then find first with count 1
Time: O(n) | Space: O(1)
"""

class Solution:
    def firstUniqChar(self, s: str) -> int:
        from collections import Counter
        count = Counter(s)
        for i, c in enumerate(s):
            if count[c] == 1:
                return i
        return -1
