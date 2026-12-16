# Problem: 1523. Count Odd Numbers in an Interval Range
# Link: https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/submissions/858251531/

class Solution:
    def countOdds(self, low: int, high: int) -> int:
    
            N= (high - low)//2

            if low%2 !=0 or high%2 !=0:
                N +=1
            return N
