"""
94. Binary Tree Inorder Traversal
https://leetcode.com/problems/binary-tree-inorder-traversal/

Difficulty: Easy
Approach: Iterative with stack
Time: O(n) | Space: O(n)
"""

class Solution:
    def inorderTraversal(self, root) -> list[int]:
        res, stack = [], []
        cur = root
        while cur or stack:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            res.append(cur.val)
            cur = cur.right
        return res
