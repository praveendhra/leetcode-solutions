"""
141. Linked List Cycle
https://leetcode.com/problems/linked-list-cycle/

Difficulty: Easy
Approach: Floyd's tortoise and hare
Time: O(n) | Space: O(1)
"""

class Solution:
    def hasCycle(self, head) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False
