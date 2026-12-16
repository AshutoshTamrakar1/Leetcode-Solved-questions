# Problem: 88. Merge Sorted Array
# Link: https://leetcode.com/problems/merge-sorted-array/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/merge-sorted-array/submissions/1972438087/

class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        nums1[:m+n] = sorted(nums1[:m]+nums2)
