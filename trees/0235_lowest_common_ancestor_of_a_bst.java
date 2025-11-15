/**
 * 235. Lowest Common Ancestor of a BST
 * https://leetcode.com/problems/lowest-common-ancestor-of-a-bst/
 *
 * Difficulty: Medium
 * Approach: Use BST property to navigate
 * Time: O(h) | Space: O(1)
 */

class Solution {
    public TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
        while (root != null) {
            if (p.val < root.val && q.val < root.val) root = root.left;
            else if (p.val > root.val && q.val > root.val) root = root.right;
            else return root;
        }
        return null;
    }
}
