/**
 * 7. Reverse Integer
 * https://leetcode.com/problems/reverse-integer/
 *
 * Difficulty: Medium
 * Approach: Pop digits and check overflow
 * Time: O(log n) | Space: O(1)
 */

class Solution {
    public int reverse(int x) {
        long rev = 0;
        while (x != 0) {
            rev = rev * 10 + x % 10;
            x /= 10;
        }
        return (rev > Integer.MAX_VALUE || rev < Integer.MIN_VALUE) ? 0 : (int) rev;
    }
}
