# Problem: 28. Find the Index of the First Occurrence in a String
# Link: https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/submissions/908521612/

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if needle in haystack:
            return haystack.find(needle)
        else:
            return -1
