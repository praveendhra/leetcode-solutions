/**
 * 54. Spiral Matrix
 * https://leetcode.com/problems/spiral-matrix/
 *
 * Difficulty: Medium
 * Approach: Layer-by-layer traversal with boundaries
 * Time: O(m*n) | Space: O(1)
 */

import java.util.*;

class Solution {
    public List<Integer> spiralOrder(int[][] matrix) {
        List<Integer> res = new ArrayList<>();
        int top = 0, bot = matrix.length - 1, left = 0, right = matrix[0].length - 1;
        while (top <= bot && left <= right) {
            for (int i = left; i <= right; i++) res.add(matrix[top][i]); top++;
            for (int i = top; i <= bot; i++) res.add(matrix[i][right]); right--;
            if (top <= bot) { for (int i = right; i >= left; i--) res.add(matrix[bot][i]); bot--; }
            if (left <= right) { for (int i = bot; i >= top; i--) res.add(matrix[i][left]); left++; }
        }
        return res;
    }
}
