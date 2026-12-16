# Problem: 4. Median of Two Sorted Arrays
# Link: https://leetcode.com/problems/median-of-two-sorted-arrays/
# Difficulty: Hard
# Language: Python3
# Submission: https://leetcode.com/problems/median-of-two-sorted-arrays/submissions/896180701/

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        num  = sorted(nums1+nums2)
        n = len(num)
        if n % 2 == 0:
            median = (num[n//2 - 1] + num[n//2]) / 2
        else:
            median = num[n//2]
        return median
