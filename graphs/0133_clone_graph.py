"""
133. Clone Graph
https://leetcode.com/problems/clone-graph/

Difficulty: Medium
Approach: BFS/DFS with visited hashmap
Time: O(V+E) | Space: O(V)
"""

class Solution:
    def cloneGraph(self, node):
        if not node: return None
        clones = {node: Node(node.val)}
        queue = [node]
        while queue:
            cur = queue.pop(0)
            for nb in cur.neighbors:
                if nb not in clones:
                    clones[nb] = Node(nb.val)
                    queue.append(nb)
                clones[cur].neighbors.append(clones[nb])
        return clones[node]
