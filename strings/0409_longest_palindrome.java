/**
 * 409. Longest Palindrome
 * https://leetcode.com/problems/longest-palindrome/
 *
 * Difficulty: Easy
 * Approach: Count chars - use pairs + at most one odd
 * Time: O(n) | Space: O(1)
 */

class Solution {
    public int longestPalindrome(String s) {
        int[] count = new int[128];
        for (char c : s.toCharArray()) count[c]++;
        int res = 0;
        for (int c : count) res += c / 2 * 2;
        return res < s.length() ? res + 1 : res;
    }
}
