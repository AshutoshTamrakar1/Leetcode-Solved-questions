# Problem: 2652. Sum Multiples
# Link: https://leetcode.com/problems/sum-multiples/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/sum-multiples/submissions/1972374325/

class Solution:
    def sumOfMultiples(self, n: int) -> int:
        sum = 0
        for i in range(1,n+1):
            if i%3==0 or i%5==0 or i%7==0:
                sum += i
        return sum
