# Problem: 1991. Find the Middle Index in Array
# Link: https://leetcode.com/problems/find-the-middle-index-in-array/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1353266705/

class Solution:
    def findMiddleIndex(self, nums: List[int]) -> int:
        left = 0
        right = sum(nums)

        for i in range(len(nums)):
            right -= nums[i]
            if left == right:
                return i

            left += nums[i]
        return -1
