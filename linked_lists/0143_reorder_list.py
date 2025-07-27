"""
143. Reorder List
https://leetcode.com/problems/reorder-list/

Difficulty: Medium
Approach: Find middle, reverse second half, merge
Time: O(n) | Space: O(1)
"""

class Solution:
    def reorderList(self, head) -> None:
        slow = fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        prev, cur = None, slow.next
        slow.next = None
        while cur:
            cur.next, prev, cur = prev, cur, cur.next
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2
