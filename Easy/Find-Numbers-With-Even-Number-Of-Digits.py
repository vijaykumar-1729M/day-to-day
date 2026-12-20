# Problem: 1295. Find Numbers with Even Number of Digits
# Link: https://leetcode.com/problems/find-numbers-with-even-number-of-digits/
# Difficulty: Easy
# Topics: Array, Math
# Language: Python3 | Runtime: 0 ms | Memory: 19.3 MB
# Solved: 2026-12-20

class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count=0
        for num in nums:
        print(count)
            if len(str(num)) % 2 == 0:
                count=count+1
