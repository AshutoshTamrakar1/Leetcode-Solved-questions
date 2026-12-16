# Problem: 2177. Find Three Consecutive Integers That Sum to a Given Number
# Link: https://leetcode.com/problems/find-three-consecutive-integers-that-sum-to-a-given-number/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/find-three-consecutive-integers-that-sum-to-a-given-number/submissions/886390638/

class Solution:
    def sumOfThree(self, num: int) -> List[int]:
        k = num//3
        if k + (k-1) + (k+1) == num:
            return [k-1,k,k+1]
        else:
            return []
