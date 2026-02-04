/**
 * 394. Decode String
 * https://leetcode.com/problems/decode-string/
 *
 * Difficulty: Medium
 * Approach: Stack to handle nested brackets
 * Time: O(n) | Space: O(n)
 */

import java.util.*;

class Solution {
    public String decodeString(String s) {
        Stack<String> strStack = new Stack<>();
        Stack<Integer> numStack = new Stack<>();
        StringBuilder cur = new StringBuilder();
        int num = 0;
        for (char c : s.toCharArray()) {
            if (Character.isDigit(c)) { num = num * 10 + (c - '0'); }
            else if (c == '[') { strStack.push(cur.toString()); numStack.push(num); cur = new StringBuilder(); num = 0; }
            else if (c == ']') { String prev = strStack.pop(); int repeat = numStack.pop(); cur = new StringBuilder(prev + cur.toString().repeat(repeat)); }
            else cur.append(c);
        }
        return cur.toString();
    }
}
