"""
200. Number of Islands
https://leetcode.com/problems/number-of-islands/

Difficulty: Medium
Approach: DFS flood fill
Time: O(m*n) | Space: O(m*n)
"""

class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        def dfs(i, j):
            if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]) or grid[i][j] != '1':
                return
            grid[i][j] = '0'
            for di, dj in [(-1,0),(1,0),(0,-1),(0,1)]:
                dfs(i + di, j + dj)
        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1':
                    dfs(i, j)
                    count += 1
        return count
