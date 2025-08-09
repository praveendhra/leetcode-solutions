/**
 * 152. Maximum Product Subarray
 * https://leetcode.com/problems/maximum-product-subarray/
 *
 * Difficulty: Medium
 * Approach: Track both min and max products
 * Time: O(n) | Space: O(1)
 */

class Solution {
    public int maxProduct(int[] nums) {
        int res = nums[0], curMax = nums[0], curMin = nums[0];
        for (int i = 1; i < nums.length; i++) {
            int tmp = curMax;
            curMax = Math.max(nums[i], Math.max(nums[i] * curMax, nums[i] * curMin));
            curMin = Math.min(nums[i], Math.min(nums[i] * tmp, nums[i] * curMin));
            res = Math.max(res, curMax);
        }
        return res;
    }
}
