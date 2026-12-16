# Problem: 1512. Number of Good Pairs
# Link: https://leetcode.com/problems/number-of-good-pairs/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/number-of-good-pairs/submissions/910398879/

class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        count = 0
        freq = {}
        for num in nums:
            f = freq.get(num, 0)
            count += f
            freq[num] = f + 1
        return count
