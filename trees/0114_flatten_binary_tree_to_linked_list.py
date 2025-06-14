"""
114. Flatten Binary Tree to Linked List
https://leetcode.com/problems/flatten-binary-tree-to-linked-list/

Difficulty: Medium
Approach: Morris traversal / reverse postorder
Time: O(n) | Space: O(1)
"""

class Solution:
    def flatten(self, root) -> None:
        cur = root
        while cur:
            if cur.left:
                prev = cur.left
                while prev.right:
                    prev = prev.right
                prev.right = cur.right
                cur.right = cur.left
                cur.left = None
            cur = cur.right
