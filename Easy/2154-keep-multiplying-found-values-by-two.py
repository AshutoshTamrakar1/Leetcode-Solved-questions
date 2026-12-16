# Problem: 2154. Keep Multiplying Found Values by Two
# Link: https://leetcode.com/problems/keep-multiplying-found-values-by-two/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/keep-multiplying-found-values-by-two/submissions/912292706/

class Solution:
    def findFinalValue(self, nums: List[int], original: int) -> int:
        nums = set(nums)
        x = original
        while x in nums:
            x = x*2
        return x
