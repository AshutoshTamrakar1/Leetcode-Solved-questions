# Problem: 3024. Type of Triangle
# Link: https://leetcode.com/problems/type-of-triangle/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/type-of-triangle/submissions/1972396087/

class Solution:
    def triangleType(self, nums: List[int]) -> str:
        a,b,c = nums
        if (a + b > c) and (a + c > b) and (b + c > a) :
            if len(set(nums)) == 1:
                return "equilateral"
            elif len(set(nums)) == 3:
                return "scalene"
            else:
                return "isosceles"
        return "none"
