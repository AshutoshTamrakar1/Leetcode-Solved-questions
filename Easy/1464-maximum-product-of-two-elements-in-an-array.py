# Problem: 1464. Maximum Product of Two Elements in an Array
# Link: https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1403902291/

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        max_prod = (nums[-1]-1)*(nums[-2]-1)

        return max_prod
