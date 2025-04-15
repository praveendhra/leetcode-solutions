/**
 * 62. Unique Paths
 * https://leetcode.com/problems/unique-paths/
 *
 * Difficulty: Medium
 * Approach: DP grid or math combinatorics
 * Time: O(m*n) | Space: O(n)
 */

class Solution {
    public int uniquePaths(int m, int n) {
        int[] dp = new int[n];
        Arrays.fill(dp, 1);
        for (int i = 1; i < m; i++)
            for (int j = 1; j < n; j++)
                dp[j] += dp[j - 1];
        return dp[n - 1];
    }
}
