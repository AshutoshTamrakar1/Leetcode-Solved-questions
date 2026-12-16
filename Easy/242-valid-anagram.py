# Problem: 242. Valid Anagram
# Link: https://leetcode.com/problems/valid-anagram/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/valid-anagram/submissions/901492179/

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(sorted(s)== sorted(t)):
            return True
        else:
            return False
