# Problem: 316. Remove Duplicate Letters
# Link: https://leetcode.com/problems/remove-duplicate-letters/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/remove-duplicate-letters/submissions/930669318/

class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        last = {c: i for i,c in enumerate(s)}
        stack = []
        for i,c in enumerate(s):
            if c not in stack:
                while stack and stack[-1] > c and i < last[stack[-1]]:
                    stack.pop()
                stack.append(c)
        return ''.join(stack)
