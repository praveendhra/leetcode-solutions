"""
235. Lowest Common Ancestor of a BST
https://leetcode.com/problems/lowest-common-ancestor-of-a-bst/

Difficulty: Medium
Approach: Use BST property to navigate
Time: O(h) | Space: O(1)
"""

class Solution:
    def lowestCommonAncestor(self, root, p, q):
        while root:
            if p.val < root.val and q.val < root.val:
                root = root.left
            elif p.val > root.val and q.val > root.val:
                root = root.right
            else:
                return root
