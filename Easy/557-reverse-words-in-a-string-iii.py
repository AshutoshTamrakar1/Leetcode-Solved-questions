# Problem: 557. Reverse Words in a String III
# Link: https://leetcode.com/problems/reverse-words-in-a-string-iii/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/reverse-words-in-a-string-iii/submissions/863354698/

class Solution:
    def reverseWords(self, s: str) -> str:
        return " ".join([w[::-1] for w in s.split(" ")])
