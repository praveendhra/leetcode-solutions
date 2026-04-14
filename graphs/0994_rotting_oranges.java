/**
 * 994. Rotting Oranges
 * https://leetcode.com/problems/rotting-oranges/
 *
 * Difficulty: Medium
 * Approach: Multi-source BFS
 * Time: O(m*n) | Space: O(m*n)
 */

import java.util.*;

class Solution {
    public int orangesRotting(int[][] grid) {
        int m = grid.length, n = grid[0].length, fresh = 0;
        Queue<int[]> q = new LinkedList<>();
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++) {
                if (grid[i][j] == 2) q.add(new int[]{i, j});
                else if (grid[i][j] == 1) fresh++;
            }
        if (fresh == 0) return 0;
        int mins = 0;
        int[][] dirs = {{-1,0},{1,0},{0,-1},{0,1}};
        while (!q.isEmpty()) {
            mins++;
            int size = q.size();
            for (int k = 0; k < size; k++) {
                int[] pos = q.poll();
                for (int[] d : dirs) {
                    int ni = pos[0]+d[0], nj = pos[1]+d[1];
                    if (ni >= 0 && ni < m && nj >= 0 && nj < n && grid[ni][nj] == 1) {
                        grid[ni][nj] = 2; fresh--; q.add(new int[]{ni, nj});
                    }
                }
            }
        }
        return fresh == 0 ? mins - 1 : -1;
    }
}
