"""
417. Pacific Atlantic Water Flow
https://leetcode.com/problems/pacific-atlantic-water-flow/

Difficulty: Medium
Approach: BFS/DFS from both oceans, find intersection
Time: O(m*n) | Space: O(m*n)
"""

class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        if not heights: return []
        m, n = len(heights), len(heights[0])
        def bfs(starts):
            visited = set(starts)
            queue = list(starts)
            while queue:
                i, j = queue.pop(0)
                for di, dj in [(-1,0),(1,0),(0,-1),(0,1)]:
                    ni, nj = i + di, j + dj
                    if 0 <= ni < m and 0 <= nj < n and (ni,nj) not in visited and heights[ni][nj] >= heights[i][j]:
                        visited.add((ni, nj))
                        queue.append((ni, nj))
            return visited
        pacific = bfs([(i,0) for i in range(m)] + [(0,j) for j in range(n)])
        atlantic = bfs([(i,n-1) for i in range(m)] + [(m-1,j) for j in range(n)])
        return [list(x) for x in pacific & atlantic]
