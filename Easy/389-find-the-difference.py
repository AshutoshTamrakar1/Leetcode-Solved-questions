# Problem: 389. Find the Difference
# Link: https://leetcode.com/problems/find-the-difference/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/find-the-difference/submissions/912638069/

class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        count = {}
        for c in s:
            count[c] = count.get(c, 0) + 1
        for c in t:
            count[c] = count.get(c, 0) - 1
            if count[c] < 0:
                return c
