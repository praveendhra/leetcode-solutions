/**
 * 169. Majority Element
 * https://leetcode.com/problems/majority-element/
 *
 * Difficulty: Easy
 * Approach: Boyer-Moore voting algorithm
 * Time: O(n) | Space: O(1)
 */

class Solution {
    public int majorityElement(int[] nums) {
        int count = 0, candidate = 0;
        for (int n : nums) {
            if (count == 0) candidate = n;
            count += (n == candidate) ? 1 : -1;
        }
        return candidate;
    }
}
