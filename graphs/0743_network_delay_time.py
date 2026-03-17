"""
743. Network Delay Time
https://leetcode.com/problems/network-delay-time/

Difficulty: Medium
Approach: Dijkstra's shortest path
Time: O(E log V) | Space: O(V+E)
"""

import heapq
from collections import defaultdict
class Solution:
    def networkDelayTime(self, times, n, k):
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))
        dist = {}
        heap = [(0, k)]
        while heap:
            d, u = heapq.heappop(heap)
            if u in dist: continue
            dist[u] = d
            for v, w in graph[u]:
                if v not in dist:
                    heapq.heappush(heap, (d + w, v))
        return max(dist.values()) if len(dist) == n else -1
