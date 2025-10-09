"""
207. Course Schedule
https://leetcode.com/problems/course-schedule/

Difficulty: Medium
Approach: Topological sort with cycle detection (BFS/Kahn's)
Time: O(V+E) | Space: O(V+E)
"""

from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for a, b in prerequisites:
            graph[b].append(a)
            indegree[a] += 1
        queue = deque(i for i in range(numCourses) if indegree[i] == 0)
        count = 0
        while queue:
            node = queue.popleft()
            count += 1
            for nb in graph[node]:
                indegree[nb] -= 1
                if indegree[nb] == 0:
                    queue.append(nb)
        return count == numCourses
