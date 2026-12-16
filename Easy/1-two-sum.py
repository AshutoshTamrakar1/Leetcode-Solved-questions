# Problem: 1. Two Sum
# Link: https://leetcode.com/problems/two-sum/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/two-sum/submissions/912656635/

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        lookup = {}
        for i, num in enumerate(nums):
            comp = target - num

            if comp in lookup:
                return [lookup[comp], i]
            else:
                lookup[num] = i
        return None
