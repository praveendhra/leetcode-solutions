"""
101. Symmetric Tree
https://leetcode.com/problems/symmetric-tree/

Difficulty: Easy
Approach: Recursive mirror check
Time: O(n) | Space: O(h)
"""

class Solution:
    def isSymmetric(self, root) -> bool:
        def mirror(a, b):
            if not a and not b: return True
            if not a or not b: return False
            return a.val == b.val and mirror(a.left, b.right) and mirror(a.right, b.left)
        return mirror(root, root) if root else True
