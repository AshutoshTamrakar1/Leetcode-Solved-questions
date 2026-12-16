# Problem: 1281. Subtract the Product and Sum of Digits of an Integer
# Link: https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer/submissions/858594109/

class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        L = [int(x) for x in str(n)]
        return math.prod(L)-sum(L)
