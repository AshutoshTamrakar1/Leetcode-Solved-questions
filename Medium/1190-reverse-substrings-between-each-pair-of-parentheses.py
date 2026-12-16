# Problem: 1190. Reverse Substrings Between Each Pair of Parentheses
# Link: https://leetcode.com/problems/reverse-substrings-between-each-pair-of-parentheses/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/reverse-substrings-between-each-pair-of-parentheses/submissions/929556240/

class Solution:
    def reverseParentheses(self, s: str) -> str:
        stack = []
        for c in s:
            if c == ')':
                temp = []
                while stack[-1] != '(':
                    temp.append(stack.pop())
                stack.pop()
                stack.extend(temp)
            else:
                stack.append(c)
        return ''.join(stack)
