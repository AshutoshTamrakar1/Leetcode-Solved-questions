# Problem: 1544. Make The String Great
# Link: https://leetcode.com/problems/make-the-string-great/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/make-the-string-great/submissions/927124192/

class Solution:
    def makeGood(self, s: str) -> str:
        stack = []
        for c in s:
            if stack and stack[-1].lower() == c.lower() and stack[-1].isupper() != c.isupper():
                stack.pop()
            else:
                stack.append(c)
        return ''.join(stack)
