/**
 * 128. Longest Consecutive Sequence
 * https://leetcode.com/problems/longest-consecutive-sequence/
 *
 * Difficulty: Medium
 * Approach: HashSet - only start counting from sequence start
 * Time: O(n) | Space: O(n)
 */

import java.util.*;

class Solution {
    public int longestConsecutive(int[] nums) {
        Set<Integer> set = new HashSet<>();
        for (int n : nums) set.add(n);
        int best = 0;
        for (int n : set) {
            if (!set.contains(n - 1)) {
                int cur = n;
                while (set.contains(cur + 1)) cur++;
                best = Math.max(best, cur - n + 1);
            }
        }
        return best;
    }
}
