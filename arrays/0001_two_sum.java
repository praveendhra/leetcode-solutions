/**
 * 1. Two Sum
 * https://leetcode.com/problems/two-sum/
 *
 * Difficulty: Easy
 * Approach: HashMap - store complement while iterating
 * Time: O(n) | Space: O(n)
 */

import java.util.*;

class Solution {
    public int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> map = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            int comp = target - nums[i];
            if (map.containsKey(comp)) return new int[]{map.get(comp), i};
            map.put(nums[i], i);
        }
        return new int[]{};
    }
}
