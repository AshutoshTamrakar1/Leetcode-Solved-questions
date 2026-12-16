# Problem: 1822. Sign of the Product of an Array
# Link: https://leetcode.com/problems/sign-of-the-product-of-an-array/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/sign-of-the-product-of-an-array/submissions/859644276/

class Solution:
    def arraySign(self, nums: List[int]) -> int:
        x=math.prod(nums)
        
        def signFunc(x):
            if x>0:
                return 1
            elif x<0:
                return -1
            else:
                return 0

        return signFunc(x)
