"""
23. Merge k Sorted Lists
https://leetcode.com/problems/merge-k-sorted-lists/

Difficulty: Hard
Approach: Min heap / priority queue
Time: O(N log k) | Space: O(k)
"""

import heapq
class Solution:
    def mergeKLists(self, lists):
        heap = []
        for i, l in enumerate(lists):
            if l:
                heapq.heappush(heap, (l.val, i, l))
        dummy = cur = ListNode(0)
        while heap:
            val, i, node = heapq.heappop(heap)
            cur.next = node
            cur = cur.next
            if node.next:
                heapq.heappush(heap, (node.next.val, i, node.next))
        return dummy.next
