# Problem: 2023. Number of Pairs of Strings With Concatenation Equal to Target
# Link: https://leetcode.com/problems/number-of-pairs-of-strings-with-concatenation-equal-to-target/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/number-of-pairs-of-strings-with-concatenation-equal-to-target/submissions/868175933/

class Solution:
    def numOfPairs(self, nums: List[str], target: str) -> int:
        count = 0
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i != j and nums[i] + nums[j] == target:
                    count+=1
        return count
