/**
 * 207. Course Schedule
 * https://leetcode.com/problems/course-schedule/
 *
 * Difficulty: Medium
 * Approach: Topological sort with cycle detection (BFS/Kahn's)
 * Time: O(V+E) | Space: O(V+E)
 */

import java.util.*;

class Solution {
    public boolean canFinish(int numCourses, int[][] prerequisites) {
        List<List<Integer>> graph = new ArrayList<>();
        int[] indegree = new int[numCourses];
        for (int i = 0; i < numCourses; i++) graph.add(new ArrayList<>());
        for (int[] p : prerequisites) { graph.get(p[1]).add(p[0]); indegree[p[0]]++; }
        Queue<Integer> q = new LinkedList<>();
        for (int i = 0; i < numCourses; i++) if (indegree[i] == 0) q.add(i);
        int count = 0;
        while (!q.isEmpty()) {
            int node = q.poll(); count++;
            for (int nb : graph.get(node)) if (--indegree[nb] == 0) q.add(nb);
        }
        return count == numCourses;
    }
}
