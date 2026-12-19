# Problem: 2413. Smallest Even Multiple
# Link: https://leetcode.com/problems/smallest-even-multiple/
# Difficulty: Easy
# Topics: Math, Number Theory
# Language: Python3 | Runtime: 0 ms | Memory: 19 MB
# Solved: 2026-12-19

class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        return n if n%2==0 else n*2
