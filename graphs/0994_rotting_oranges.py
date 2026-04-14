"""
994. Rotting Oranges
https://leetcode.com/problems/rotting-oranges/

Difficulty: Medium
Approach: Multi-source BFS
Time: O(m*n) | Space: O(m*n)
"""

from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        queue = deque()
        fresh = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2: queue.append((i, j))
                elif grid[i][j] == 1: fresh += 1
        if fresh == 0: return 0
        minutes = 0
        while queue:
            minutes += 1
            for _ in range(len(queue)):
                i, j = queue.popleft()
                for di, dj in [(-1,0),(1,0),(0,-1),(0,1)]:
                    ni, nj = i+di, j+dj
                    if 0 <= ni < m and 0 <= nj < n and grid[ni][nj] == 1:
                        grid[ni][nj] = 2
                        fresh -= 1
                        queue.append((ni, nj))
        return minutes - 1 if fresh == 0 else -1
