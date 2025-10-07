"""
206. Reverse Linked List
https://leetcode.com/problems/reverse-linked-list/

Difficulty: Easy
Approach: Iterative pointer reversal
Time: O(n) | Space: O(1)
"""

class Solution:
    def reverseList(self, head):
        prev = None
        while head:
            head.next, prev, head = prev, head, head.next
        return prev
