/**
 * 268. Missing Number
 * https://leetcode.com/problems/missing-number/
 *
 * Difficulty: Easy
 * Approach: Gauss sum formula or XOR
 * Time: O(n) | Space: O(1)
 */

class Solution {
    public int missingNumber(int[] nums) {
        int n = nums.length, sum = n * (n + 1) / 2;
        for (int x : nums) sum -= x;
        return sum;
    }
}
