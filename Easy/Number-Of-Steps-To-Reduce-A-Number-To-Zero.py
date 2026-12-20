# Problem: 1342. Number of Steps to Reduce a Number to Zero
# Link: https://leetcode.com/problems/number-of-steps-to-reduce-a-number-to-zero/
# Difficulty: Easy
# Topics: Math, Bit Manipulation
# Language: Python3 | Runtime: 0 ms | Memory: 19.3 MB
# Solved: 2026-12-20

class Solution:
    def numberOfSteps(self, num: int) -> int:
        steps = 0
        while num > 0:
            if num % 2 == 0:
                num //= 2
            else:
                num -= 1
            steps += 1
        return steps
