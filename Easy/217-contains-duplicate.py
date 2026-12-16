# Problem: 217. Contains Duplicate
# Link: https://leetcode.com/problems/contains-duplicate/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/contains-duplicate/submissions/901496430/

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        if len(nums) == len(set(nums)):
            return False
        else:
            return True
