/**
 * 202. Happy Number
 * https://leetcode.com/problems/happy-number/
 *
 * Difficulty: Easy
 * Approach: Floyd's cycle detection on digit sum
 * Time: O(log n) | Space: O(1)
 */

class Solution {
    public boolean isHappy(int n) {
        int slow = n, fast = getNext(n);
        while (fast != 1 && slow != fast) {
            slow = getNext(slow);
            fast = getNext(getNext(fast));
        }
        return fast == 1;
    }
    private int getNext(int n) {
        int sum = 0;
        while (n > 0) { int d = n % 10; sum += d * d; n /= 10; }
        return sum;
    }
}
