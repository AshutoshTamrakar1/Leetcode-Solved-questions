# Problem: 1356. Sort Integers by The Number of 1 Bits
# Link: https://leetcode.com/problems/sort-integers-by-the-number-of-1-bits/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/sort-integers-by-the-number-of-1-bits/submissions/901481757/

class Solution:
    def sortByBits(self, arr: List[int]) -> List[int]:
        return sorted(arr, key=lambda x: [bin(x).count('1'), x])
