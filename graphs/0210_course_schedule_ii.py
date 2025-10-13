"""
210. Course Schedule II
https://leetcode.com/problems/course-schedule-ii/

Difficulty: Medium
Approach: Topological sort returning order
Time: O(V+E) | Space: O(V+E)
"""

from collections import deque
class Solution:
    def findOrder(self, numCourses, prerequisites):
        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for a, b in prerequisites:
            graph[b].append(a)
            indegree[a] += 1
        queue = deque(i for i in range(numCourses) if indegree[i] == 0)
        order = []
        while queue:
            node = queue.popleft()
            order.append(node)
            for nb in graph[node]:
                indegree[nb] -= 1
                if indegree[nb] == 0: queue.append(nb)
        return order if len(order) == numCourses else []
