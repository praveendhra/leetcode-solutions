/**
 * 70. Climbing Stairs
 * https://leetcode.com/problems/climbing-stairs/
 *
 * Difficulty: Easy
 * Approach: Fibonacci-style DP
 * Time: O(n) | Space: O(1)
 */

class Solution {
    public int climbStairs(int n) {
        int a = 1, b = 1;
        for (int i = 1; i < n; i++) { int tmp = b; b += a; a = tmp; }
        return b;
    }
}
