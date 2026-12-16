# Problem: 2341. Maximum Number of Pairs in Array
# Link: https://leetcode.com/problems/maximum-number-of-pairs-in-array/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/maximum-number-of-pairs-in-array/submissions/911615189/

class Solution:
    def numberOfPairs(self, nums: List[int]) -> List[int]:
        d = {}
        for num in nums:
            if num in d:
                d[num] += 1
            else:
                d[num] = 1
        pair = 0
        leftover = 0
        for key in d:
            if d[key] % 2 == 0:
                pair += d[key] // 2
                
            else:
                pair += (d[key] - 1) // 2
                leftover += 1

        return [pair, leftover]
