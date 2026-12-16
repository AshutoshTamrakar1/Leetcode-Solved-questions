# Problem: 643. Maximum Average Subarray I
# Link: https://leetcode.com/problems/maximum-average-subarray-i/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/maximum-average-subarray-i/submissions/1347741120/

class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        n = len(nums)
        window_sum = sum(nums[:k])  
        max_avg = window_sum / k

        for i in range(k, n):
            window_sum += nums[i] - nums[i - k]
            max_avg = max(max_avg, window_sum / k)

        return max_avg
