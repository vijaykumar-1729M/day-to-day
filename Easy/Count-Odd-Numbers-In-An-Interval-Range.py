# Problem: 1523. Count Odd Numbers in an Interval Range
# Link: https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/
# Difficulty: Easy
# Topics: Math
# Language: Python3 | Runtime: 46 ms | Memory: 19.2 MB
# Solved: 2026-12-19

class Solution:
    def countOdds(self, low, high):
        return (high + 1) // 2 - low // 2
