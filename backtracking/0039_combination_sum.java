/**
 * 39. Combination Sum
 * https://leetcode.com/problems/combination-sum/
 *
 * Difficulty: Medium
 * Approach: Backtracking with reuse of elements
 * Time: O(N^(T/M)) | Space: O(T/M)
 */

import java.util.*;

class Solution {
    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        List<List<Integer>> res = new ArrayList<>();
        bt(candidates, 0, target, new ArrayList<>(), res);
        return res;
    }
    private void bt(int[] c, int start, int remain, List<Integer> path, List<List<Integer>> res) {
        if (remain == 0) { res.add(new ArrayList<>(path)); return; }
        for (int i = start; i < c.length; i++) {
            if (c[i] > remain) continue;
            path.add(c[i]);
            bt(c, i, remain - c[i], path, res);
            path.remove(path.size() - 1);
        }
    }
}
