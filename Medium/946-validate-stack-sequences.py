# Problem: 946. Validate Stack Sequences
# Link: https://leetcode.com/problems/validate-stack-sequences/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/validate-stack-sequences/submissions/928913548/

class Solution:
    def validateStackSequences(self, pushed: List[int], popped: List[int]) -> bool:
        stack = []
        j = 0
        for i in range(len(pushed)):
            stack.append(pushed[i])
        
            while stack and stack[-1] == popped[j]:
                stack.pop()
                j += 1
        if len(stack) == 0:
            return True
        else:
            return False
