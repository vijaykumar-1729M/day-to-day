# Problem: 2469. Convert the Temperature
# Link: https://leetcode.com/problems/convert-the-temperature/
# Difficulty: Easy
# Topics: Math
# Language: Python3 | Runtime: 0 ms (Beats 100.0%) | Memory: 19.2 MB (Beats 33.9%)
# Solved: 2026-12-19

class Solution:
    def convertTemperature(self, celsius: float) -> list[float]:
            kelvin = celsius + 273.15
            fahrenheit = celsius * 1.80 + 32.00
            return [kelvin, fahrenheit]
