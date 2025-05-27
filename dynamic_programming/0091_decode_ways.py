"""
91. Decode Ways
https://leetcode.com/problems/decode-ways/

Difficulty: Medium
Approach: DP - check single and double digit validity
Time: O(n) | Space: O(1)
"""

class Solution:
    def numDecodings(self, s: str) -> int:
        if not s or s[0] == '0': return 0
        prev2, prev1 = 1, 1
        for i in range(1, len(s)):
            cur = 0
            if s[i] != '0': cur += prev1
            two = int(s[i-1:i+1])
            if 10 <= two <= 26: cur += prev2
            prev2, prev1 = prev1, cur
        return prev1
