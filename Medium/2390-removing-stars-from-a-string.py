# Problem: 2390. Removing Stars From a String
# Link: https://leetcode.com/problems/removing-stars-from-a-string/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1355286969/

class Solution:
    def removeStars(self, s: str) -> str:
        stack = []
        for i in s:
            if i == '*':
                stack.pop()
            else:
                stack.append(i)
        return ''.join(stack)
