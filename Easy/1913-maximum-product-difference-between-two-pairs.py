# Problem: 1913. Maximum Product Difference Between Two Pairs
# Link: https://leetcode.com/problems/maximum-product-difference-between-two-pairs/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/maximum-product-difference-between-two-pairs/submissions/898139011/

class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        n = sorted(nums)
        w,x,y,z = n[-1],n[-2],n[0],n[1]
        return w*x - y*z
