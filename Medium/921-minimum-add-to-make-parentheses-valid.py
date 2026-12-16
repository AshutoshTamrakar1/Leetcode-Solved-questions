# Problem: 921. Minimum Add to Make Parentheses Valid
# Link: https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/submissions/928360365/

class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        stack = []
        for  c in s:
            if c == '(':
                stack.append('(')
            elif c == ')':
                if stack and stack[-1] == '(':
                    stack.pop()
                else:
                    stack.append(')')
                
        return len(stack)
