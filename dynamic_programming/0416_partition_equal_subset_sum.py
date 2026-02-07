"""
416. Partition Equal Subset Sum
https://leetcode.com/problems/partition-equal-subset-sum/

Difficulty: Medium
Approach: DP - subset sum problem
Time: O(n * sum) | Space: O(sum)
"""

class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total % 2: return False
        target = total // 2
        dp = {0}
        for n in nums:
            dp = dp | {x + n for x in dp}
            if target in dp: return True
        return target in dp
