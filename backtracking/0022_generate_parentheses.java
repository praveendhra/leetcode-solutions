/**
 * 22. Generate Parentheses
 * https://leetcode.com/problems/generate-parentheses/
 *
 * Difficulty: Medium
 * Approach: Backtracking - track open/close count
 * Time: O(4^n/sqrt(n)) | Space: O(n)
 */

import java.util.*;

class Solution {
    public List<String> generateParenthesis(int n) {
        List<String> res = new ArrayList<>();
        bt(res, new StringBuilder(), 0, 0, n);
        return res;
    }
    private void bt(List<String> res, StringBuilder sb, int open, int close, int n) {
        if (sb.length() == 2 * n) { res.add(sb.toString()); return; }
        if (open < n) { sb.append('('); bt(res, sb, open + 1, close, n); sb.deleteCharAt(sb.length() - 1); }
        if (close < open) { sb.append(')'); bt(res, sb, open, close + 1, n); sb.deleteCharAt(sb.length() - 1); }
    }
}
