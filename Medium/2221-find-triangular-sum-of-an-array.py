# Problem: 2221. Find Triangular Sum of an Array
# Link: https://leetcode.com/problems/find-triangular-sum-of-an-array/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/find-triangular-sum-of-an-array/submissions/883188065/

class Solution:
    def triangularSum(self, nums: List[int]) -> int:
        l = []
        if len(nums) == 1:
            return nums[0]
        if len(l) == 1:
            return l[0]
        
        for i in range(len(nums)-1):
            l.append((nums[i]+nums[i+1])% 10)
        return self.triangularSum(l)
