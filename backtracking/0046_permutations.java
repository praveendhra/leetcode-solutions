/**
 * 46. Permutations
 * https://leetcode.com/problems/permutations/
 *
 * Difficulty: Medium
 * Approach: Backtracking - swap elements
 * Time: O(n!) | Space: O(n)
 */

import java.util.*;

class Solution {
    public List<List<Integer>> permute(int[] nums) {
        List<List<Integer>> res = new ArrayList<>();
        bt(nums, new ArrayList<>(), new boolean[nums.length], res);
        return res;
    }
    private void bt(int[] nums, List<Integer> path, boolean[] used, List<List<Integer>> res) {
        if (path.size() == nums.length) { res.add(new ArrayList<>(path)); return; }
        for (int i = 0; i < nums.length; i++) {
            if (used[i]) continue;
            used[i] = true; path.add(nums[i]);
            bt(nums, path, used, res);
            used[i] = false; path.remove(path.size() - 1);
        }
    }
}
