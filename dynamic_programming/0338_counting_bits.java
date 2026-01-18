/**
 * 338. Counting Bits
 * https://leetcode.com/problems/counting-bits/
 *
 * Difficulty: Easy
 * Approach: DP using i >> 1 relationship
 * Time: O(n) | Space: O(n)
 */

class Solution {
    public int[] countBits(int n) {
        int[] dp = new int[n + 1];
        for (int i = 1; i <= n; i++)
            dp[i] = dp[i >> 1] + (i & 1);
        return dp;
    }
}
