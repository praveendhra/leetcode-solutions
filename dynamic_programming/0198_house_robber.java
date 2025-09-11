/**
 * 198. House Robber
 * https://leetcode.com/problems/house-robber/
 *
 * Difficulty: Medium
 * Approach: DP - rob or skip each house
 * Time: O(n) | Space: O(1)
 */

class Solution {
    public int rob(int[] nums) {
        int prev2 = 0, prev1 = 0;
        for (int n : nums) {
            int tmp = prev1;
            prev1 = Math.max(prev1, prev2 + n);
            prev2 = tmp;
        }
        return prev1;
    }
}
