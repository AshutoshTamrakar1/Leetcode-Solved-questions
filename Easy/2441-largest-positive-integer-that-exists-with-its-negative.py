# Problem: 2441. Largest Positive Integer That Exists With Its Negative
# Link: https://leetcode.com/problems/largest-positive-integer-that-exists-with-its-negative/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/largest-positive-integer-that-exists-with-its-negative/submissions/914824152/

class Solution:
    def findMaxK(self, nums: List[int]) -> int:
        nums_set = set(nums)
        k = -1
        for num in nums:
            if -num in nums_set and abs(num) > k:
                k = abs(num)
        return k
