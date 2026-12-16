# Problem: 58. Length of Last Word
# Link: https://leetcode.com/problems/length-of-last-word/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/length-of-last-word/submissions/875569868/

class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        l = s.split()
        return len(l[-1])
