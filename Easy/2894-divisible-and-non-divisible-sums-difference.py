# Problem: 2894. Divisible and Non-divisible Sums Difference
# Link: https://leetcode.com/problems/divisible-and-non-divisible-sums-difference/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/divisible-and-non-divisible-sums-difference/submissions/1972383805/

class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        num1 = 0
        num2 = 0
        for i in range(1,n+1):
            if i%m != 0:
                num1 += i
            
            if i%m == 0:
                num2 += i

        return num1 - num2
