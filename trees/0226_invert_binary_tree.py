"""
226. Invert Binary Tree
https://leetcode.com/problems/invert-binary-tree/

Difficulty: Easy
Approach: Recursive swap left and right
Time: O(n) | Space: O(h)
"""

class Solution:
    def invertTree(self, root):
        if not root: return None
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root
