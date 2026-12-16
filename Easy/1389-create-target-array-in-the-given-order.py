# Problem: 1389. Create Target Array in the Given Order
# Link: https://leetcode.com/problems/create-target-array-in-the-given-order/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/create-target-array-in-the-given-order/submissions/881920974/

class Solution:
    def createTargetArray(self, nums: List[int], index: List[int]) -> List[int]:
        l = []
        for i in range(len(nums)):
            l.insert(index[i],nums[i])
        return l
