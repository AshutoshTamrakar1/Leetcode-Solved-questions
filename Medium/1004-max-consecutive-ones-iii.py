# Problem: 1004. Max Consecutive Ones III
# Link: https://leetcode.com/problems/max-consecutive-ones-iii/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/max-consecutive-ones-iii/submissions/1350850236/

class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        n = len(nums)
        i = 0
        max_len = 0
        
        for j in range(n):

            if nums[j] == 0 :
                k -= 1
                while k < 0:
                    if nums[i]==0:
                        k += 1
                    i += 1
            max_len = max(max_len,j-i+1)
        return max_len
