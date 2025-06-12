"""
105. Construct Binary Tree from Preorder and Inorder Traversal
https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/

Difficulty: Medium
Approach: Recursion with index map
Time: O(n) | Space: O(n)
"""

class Solution:
    def buildTree(self, preorder, inorder):
        inorder_map = {v: i for i, v in enumerate(inorder)}
        self.pre_idx = 0
        def build(lo, hi):
            if lo > hi: return None
            val = preorder[self.pre_idx]
            self.pre_idx += 1
            root = TreeNode(val)
            mid = inorder_map[val]
            root.left = build(lo, mid - 1)
            root.right = build(mid + 1, hi)
            return root
        return build(0, len(inorder) - 1)
