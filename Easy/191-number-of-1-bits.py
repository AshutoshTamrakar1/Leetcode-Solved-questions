# Problem: 191. Number of 1 Bits
# Link: https://leetcode.com/problems/number-of-1-bits/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/number-of-1-bits/submissions/858592544/

class Solution:
    def hammingWeight(self, n: int) -> int:
        return bin(n).count('1')
