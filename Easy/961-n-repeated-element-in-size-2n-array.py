# Problem: 961. N-Repeated Element in Size 2N Array
# Link: https://leetcode.com/problems/n-repeated-element-in-size-2n-array/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/n-repeated-element-in-size-2n-array/submissions/911592076/

class Solution:
    def repeatedNTimes(self, nums: List[int]) -> int:
        freq = {}
        n = len(nums)/2
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        
        for key, value in freq.items():
            if value == n:
                return key
