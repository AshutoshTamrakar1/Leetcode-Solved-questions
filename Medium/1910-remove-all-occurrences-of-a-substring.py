# Problem: 1910. Remove All Occurrences of a Substring
# Link: https://leetcode.com/problems/remove-all-occurrences-of-a-substring/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/remove-all-occurrences-of-a-substring/submissions/862234483/

class Solution:
    def removeOccurrences(self, s: str, part: str) -> str:
        for words in s:
            if part in s:
                s = s.replace(part,"",1)
        return s
