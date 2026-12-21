# Problem: 1480. Running Sum of 1d Array
# Link: https://leetcode.com/problems/running-sum-of-1d-array/
# Difficulty: Easy
# Topics: Array, Prefix Sum
# Language: Python3 | Runtime: 0 ms | Memory: 19.1 MB
# Solved: 2026-12-21

class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        for i in range(1, len(nums)):
            nums[i] += nums[i - 1]
        return nums
