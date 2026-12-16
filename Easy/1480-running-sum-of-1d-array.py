# Problem: 1480. Running Sum of 1d Array
# Link: https://leetcode.com/problems/running-sum-of-1d-array/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/running-sum-of-1d-array/submissions/880703126/

class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        l=[]
        sum = 0
        for i in range(len(nums)):
            sum = sum +nums[i]
            l.append(sum)
        return l
