# Problem: 189. Rotate Array
# Link: https://leetcode.com/problems/rotate-array/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/rotate-array/submissions/904872688/

class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        p = (len(nums) - k) % len(nums)
        nums[:] = nums[p:] + nums[:p]
