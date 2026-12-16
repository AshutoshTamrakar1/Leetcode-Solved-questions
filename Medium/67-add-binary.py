# Problem: 67. Add Binary
# Link: https://leetcode.com/problems/add-binary/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/add-binary/submissions/899350797/

class Solution:
    def addBinary(self, a: str, b: str) -> str:
        sum = bin(int(a, 2) + int(b, 2))
        return sum[2:]
