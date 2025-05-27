/**
 * 91. Decode Ways
 * https://leetcode.com/problems/decode-ways/
 *
 * Difficulty: Medium
 * Approach: DP - check single and double digit validity
 * Time: O(n) | Space: O(1)
 */

class Solution {
    public int numDecodings(String s) {
        if (s.charAt(0) == '0') return 0;
        int prev2 = 1, prev1 = 1;
        for (int i = 1; i < s.length(); i++) {
            int cur = 0;
            if (s.charAt(i) != '0') cur += prev1;
            int two = Integer.parseInt(s.substring(i - 1, i + 1));
            if (two >= 10 && two <= 26) cur += prev2;
            prev2 = prev1; prev1 = cur;
        }
        return prev1;
    }
}
