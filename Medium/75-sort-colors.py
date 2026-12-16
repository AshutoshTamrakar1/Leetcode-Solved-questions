# Problem: 75. Sort Colors
# Link: https://leetcode.com/problems/sort-colors/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/sort-colors/submissions/897427311/

class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        nums[:] = [0]*nums.count(0) + [1]*nums.count(1) + [2]*nums.count(2)
