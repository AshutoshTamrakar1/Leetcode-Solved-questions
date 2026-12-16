# Problem: 976. Largest Perimeter Triangle
# Link: https://leetcode.com/problems/largest-perimeter-triangle/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/largest-perimeter-triangle/submissions/859069248/

class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
        nums.sort(reverse=True)
        peri=0
        n=len(nums)
        for i in range(0,n-2):
            if nums[i+1]+nums[i+2]>nums[i]:
                peri=max(peri,nums[i]+nums[i+1]+nums[i+2])
                break

        return peri
