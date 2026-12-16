# Problem: 1614. Maximum Nesting Depth of the Parentheses
# Link: https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses/submissions/925469074/

class Solution:
    def maxDepth(self, s: str) -> int:
        stack = []
        depth = 0
        for i in range(len(s)):
            if s[i] == '(':
                stack.append('(')
                depth = max(depth, len(stack))
            elif s[i] == ')' :
                stack.pop()
        return depth
