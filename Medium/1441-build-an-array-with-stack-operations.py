# Problem: 1441. Build an Array With Stack Operations
# Link: https://leetcode.com/problems/build-an-array-with-stack-operations/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/build-an-array-with-stack-operations/submissions/928425128/

class Solution:
    def buildArray(self, target: List[int], n: int) -> List[str]:
        stream = []
        stack = []
        for i in range(1,n+1):
            if stream == target:
                return stack
            else:
                stream.append(i)
                stack.append('Push')
                if stream and stream[-1] not in target:
                    stream.pop()
                    stack.append('Pop')
        return stack
