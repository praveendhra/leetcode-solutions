"""
2. Add Two Numbers
https://leetcode.com/problems/add-two-numbers/

Difficulty: Medium
Approach: Simulate addition with carry
Time: O(max(m,n)) | Space: O(max(m,n))
"""

class Solution:
    def addTwoNumbers(self, l1, l2):
        dummy = cur = ListNode(0)
        carry = 0
        while l1 or l2 or carry:
            val = carry
            if l1: val += l1.val; l1 = l1.next
            if l2: val += l2.val; l2 = l2.next
            carry, val = divmod(val, 10)
            cur.next = ListNode(val)
            cur = cur.next
        return dummy.next
