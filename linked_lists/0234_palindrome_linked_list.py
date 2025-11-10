"""
234. Palindrome Linked List
https://leetcode.com/problems/palindrome-linked-list/

Difficulty: Easy
Approach: Find middle, reverse second half, compare
Time: O(n) | Space: O(1)
"""

class Solution:
    def isPalindrome(self, head) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        prev = None
        while slow:
            slow.next, prev, slow = prev, slow, slow.next
        while prev:
            if head.val != prev.val: return False
            head = head.next
            prev = prev.next
        return True
