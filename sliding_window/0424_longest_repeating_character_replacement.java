/**
 * 424. Longest Repeating Character Replacement
 * https://leetcode.com/problems/longest-repeating-character-replacement/
 *
 * Difficulty: Medium
 * Approach: Sliding window tracking max frequency char
 * Time: O(n) | Space: O(1)
 */

class Solution {
    public int characterReplacement(String s, int k) {
        int[] count = new int[26];
        int left = 0, maxFreq = 0, res = 0;
        for (int right = 0; right < s.length(); right++) {
            maxFreq = Math.max(maxFreq, ++count[s.charAt(right) - 'A']);
            if (right - left + 1 - maxFreq > k) count[s.charAt(left++) - 'A']--;
            res = Math.max(res, right - left + 1);
        }
        return res;
    }
}
