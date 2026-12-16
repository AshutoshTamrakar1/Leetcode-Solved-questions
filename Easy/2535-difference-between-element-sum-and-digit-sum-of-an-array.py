# Problem: 2535. Difference Between Element Sum and Digit Sum of an Array
# Link: https://leetcode.com/problems/difference-between-element-sum-and-digit-sum-of-an-array/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/difference-between-element-sum-and-digit-sum-of-an-array/submissions/885776346/

class Solution:
    def differenceOfSum(self, nums: List[int]) -> int:
        s = sum(nums)
        l = []
        for num in nums:
            l.append(str(num))
        
        l = ''.join(l)
        a = 0
        for char in l:
            a = a+ int(char)

        return s-a
