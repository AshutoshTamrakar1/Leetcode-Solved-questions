# Problem: 372. Super Pow
# Link: https://leetcode.com/problems/super-pow/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/super-pow/submissions/894275863/

class Solution:
    def superPow(self, a: int, b: List[int]) -> int:
        b= int("".join(map(str, b)))
        return pow(a,b,1337)
