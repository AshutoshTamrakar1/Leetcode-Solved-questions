# Problem: 1780. Check if Number is a Sum of Powers of Three
# Link: https://leetcode.com/problems/check-if-number-is-a-sum-of-powers-of-three/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/check-if-number-is-a-sum-of-powers-of-three/submissions/907271921/

class Solution:
    def checkPowersOfThree(self, n: int) -> bool:
        ternary = ""
        while n > 0:
            ternary = str(n % 3) + ternary
            n //= 3
  
        for digit in ternary:
            if digit == "2":
                return False
  
        return True
