# Problem: 1493. Longest Subarray of 1's After Deleting One Element
# Link: https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/submissions/1350929158/

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        i = 0
        k = 1
        max_len = 0
        
        for j in range(n):
            if nums[j] == 0:
                k -= 1
                while k < 0:
                    if nums[i] == 0:
                        k += 1
                    i += 1
            max_len = max(max_len, j - i + 1)

        return max_len - 1
