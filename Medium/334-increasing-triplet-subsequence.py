# Problem: 334. Increasing Triplet Subsequence
# Link: https://leetcode.com/problems/increasing-triplet-subsequence/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/increasing-triplet-subsequence/submissions/1339335814/

class Solution:
    def increasingTriplet(self, nums: List[int]) -> bool:
        n = len(nums)
        left = [1] * n
        right = [1] * n

        min_so_far = float('inf')
        for i in range(n):
            min_so_far = min(min_so_far, nums[i])
            left[i] = min_so_far

        max_so_far = float('-inf')
        for j in range(n - 1, -1, -1):
            max_so_far = max(max_so_far, nums[j])
            right[j] = max_so_far  

        for k in range(n):
            if left[k] < nums[k] < right[k]:
                return True

        return False
