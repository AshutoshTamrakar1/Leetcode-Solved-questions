# Problem: 20. Valid Parentheses
# Link: https://leetcode.com/problems/valid-parentheses/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/valid-parentheses/submissions/927141770/

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c in '([{':
                stack.append(c)
            else:
                if not stack:
                    return False
                top = stack.pop()
                if c == ')' and top != '(':
                    return False
                elif c == ']' and top != '[':
                    return False
                elif c == '}' and top != '{':
                    return False
        return len(stack) == 0
