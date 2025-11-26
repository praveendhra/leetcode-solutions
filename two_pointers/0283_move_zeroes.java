/**
 * 283. Move Zeroes
 * https://leetcode.com/problems/move-zeroes/
 *
 * Difficulty: Easy
 * Approach: Two pointers - move non-zeros forward
 * Time: O(n) | Space: O(1)
 */

class Solution {
    public void moveZeroes(int[] nums) {
        int slow = 0;
        for (int fast = 0; fast < nums.length; fast++) {
            if (nums[fast] != 0) {
                int tmp = nums[slow]; nums[slow] = nums[fast]; nums[fast] = tmp;
                slow++;
            }
        }
    }
}
