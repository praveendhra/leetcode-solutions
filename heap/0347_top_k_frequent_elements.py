"""
347. Top K Frequent Elements
https://leetcode.com/problems/top-k-frequent-elements/

Difficulty: Medium
Approach: Bucket sort by frequency
Time: O(n) | Space: O(n)
"""

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        from collections import Counter
        count = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            buckets[freq].append(num)
        res = []
        for i in range(len(buckets) - 1, -1, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k: return res
        return res
