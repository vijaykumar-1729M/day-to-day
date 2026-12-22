# Problem: 3. Longest Substring Without Repeating Characters
# Link: https://leetcode.com/problems/longest-substring-without-repeating-characters/
# Difficulty: Medium
# Topics: Hash Table, String, Sliding Window
# Language: Python3 | Runtime: 0 ms | Memory: 19.1 MB
# Solved: 2026-12-22

seen.remove(s[left])
                left += 1

            seen.add(s[right])

            max_length = max(max_length, right - left + 1)

        return max_length
