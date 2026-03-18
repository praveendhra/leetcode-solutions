/**
 * 875. Koko Eating Bananas
 * https://leetcode.com/problems/koko-eating-bananas/
 *
 * Difficulty: Medium
 * Approach: Binary search on eating speed
 * Time: O(n log m) | Space: O(1)
 */

class Solution {
    public int minEatingSpeed(int[] piles, int h) {
        int l = 1, r = 0;
        for (int p : piles) r = Math.max(r, p);
        while (l < r) {
            int m = l + (r - l) / 2, hours = 0;
            for (int p : piles) hours += (p + m - 1) / m;
            if (hours <= h) r = m; else l = m + 1;
        }
        return l;
    }
}
