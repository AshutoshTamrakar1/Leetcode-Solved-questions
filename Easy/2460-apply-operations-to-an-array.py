# Problem: 2460. Apply Operations to an Array
# Link: https://leetcode.com/problems/apply-operations-to-an-array/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/apply-operations-to-an-array/submissions/907910870/

class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        for i in range(len(nums)-1):
            if nums[i] == nums[i + 1]:
                nums[i] = nums[i] * 2
                nums[i + 1] = 0
        
        for i in range(nums.count(0)):
            nums.remove(0)
            nums.append(0)
        return nums
