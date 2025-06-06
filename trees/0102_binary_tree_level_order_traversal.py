"""
102. Binary Tree Level Order Traversal
https://leetcode.com/problems/binary-tree-level-order-traversal/

Difficulty: Medium
Approach: BFS with queue
Time: O(n) | Space: O(n)
"""

from collections import deque
class Solution:
    def levelOrder(self, root) -> list[list[int]]:
        if not root: return []
        res, q = [], deque([root])
        while q:
            level = []
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)
                if node.left: q.append(node.left)
                if node.right: q.append(node.right)
            res.append(level)
        return res
