# Problem: 977. Squares of a Sorted Array
# Link: https://leetcode.com/problems/squares-of-a-sorted-array/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/squares-of-a-sorted-array/submissions/1972406747/

class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        return (sorted([x**2 for x in nums]))
