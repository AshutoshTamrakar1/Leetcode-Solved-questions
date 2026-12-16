# Problem: 1636. Sort Array by Increasing Frequency
# Link: https://leetcode.com/problems/sort-array-by-increasing-frequency/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/sort-array-by-increasing-frequency/submissions/914173416/

class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        freq = {}
        for num in nums:
            freq[num] = freq.get(num,0) +1
        result = sorted(nums, key=lambda x: (freq[x], -x))
        return result
