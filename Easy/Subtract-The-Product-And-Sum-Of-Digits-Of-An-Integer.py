# Problem: 1281. Subtract the Product and Sum of Digits of an Integer
# Link: https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer/
# Difficulty: Easy
# Topics: Math
# Language: Python3 | Runtime: 0 ms (Beats 100.0%) | Memory: 19.1 MB (Beats 59.5%)
# Solved: 2026-12-19

class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        product = 1
        total_sum = 0
        
        while n > 0:
            digit = n % 10
            product *= digit
            total_sum += digit
            n //= 10
