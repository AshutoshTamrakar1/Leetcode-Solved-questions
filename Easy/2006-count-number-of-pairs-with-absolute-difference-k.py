# Problem: 2006. Count Number of Pairs With Absolute Difference K
# Link: https://leetcode.com/problems/count-number-of-pairs-with-absolute-difference-k/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/count-number-of-pairs-with-absolute-difference-k/submissions/904055262/

class Solution:
    def countKDifference(self, nums: List[int], k: int) -> int:
        count = 0
        for i in nums:
            for j in nums:
                if i - j == k or j-i == k:
                    count +=1
        return count//2
