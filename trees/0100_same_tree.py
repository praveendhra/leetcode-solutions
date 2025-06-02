"""
100. Same Tree
https://leetcode.com/problems/same-tree/

Difficulty: Easy
Approach: Recursive comparison
Time: O(n) | Space: O(h)
"""

class Solution:
    def isSameTree(self, p, q) -> bool:
        if not p and not q: return True
        if not p or not q: return False
        return p.val == q.val and self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
