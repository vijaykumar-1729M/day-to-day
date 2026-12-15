# Problem: 2469. Convert the Temperature
# Link: https://leetcode.com/problems/convert-the-temperature/
# Difficulty: Easy
# Topics: Math
# Language: Python | Runtime: 0 ms (Beats 100.0%) | Memory: 12.1 MB (Beats 78.3%)
# Solved: 2026-12-15

class Solution(object):
    def convertTemperature(self, celsius):
        kelvin = celsius + 273.15
        fahrenheit = celsius * 1.80 + 32.00
        return [kelvin, fahrenheit]
