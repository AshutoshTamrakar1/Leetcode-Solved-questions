# Problem: 724. Find Pivot Index
# Link: https://leetcode.com/problems/find-pivot-index/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/find-pivot-index/submissions/1352309903/

class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        left = 0
        right = sum(nums)

        for i in range(len(nums)):
            right -= nums[i]
            if left == right:
                return i

            left += nums[i]
        return -1
