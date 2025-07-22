/**
 * 136. Single Number
 * https://leetcode.com/problems/single-number/
 *
 * Difficulty: Easy
 * Approach: XOR all numbers - pairs cancel out
 * Time: O(n) | Space: O(1)
 */

class Solution {
    public int singleNumber(int[] nums) {
        int res = 0;
        for (int n : nums) res ^= n;
        return res;
    }
}
