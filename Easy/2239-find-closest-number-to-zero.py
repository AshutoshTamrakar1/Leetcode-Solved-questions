# Problem: 2239. Find Closest Number to Zero
# Link: https://leetcode.com/problems/find-closest-number-to-zero/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1369842436/

class Solution:
    def findClosestNumber(self, nums: List[int]) -> int:
        closest = (nums[0])
        for i in nums:
            if abs(i) < abs(closest):
                closest = i

        if closest < 0 and abs(closest) in nums:
            return abs(closest)
        else:
            return closest
