/**
 * 139. Word Break
 * https://leetcode.com/problems/word-break/
 *
 * Difficulty: Medium
 * Approach: DP - check all prefixes in wordDict
 * Time: O(n²) | Space: O(n)
 */

import java.util.*;

class Solution {
    public boolean wordBreak(String s, List<String> wordDict) {
        Set<String> words = new HashSet<>(wordDict);
        boolean[] dp = new boolean[s.length() + 1];
        dp[0] = true;
        for (int i = 1; i <= s.length(); i++) {
            for (int j = 0; j < i; j++) {
                if (dp[j] && words.contains(s.substring(j, i))) { dp[i] = true; break; }
            }
        }
        return dp[s.length()];
    }
}
