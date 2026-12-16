# Problem: 1385. Find the Distance Value Between Two Arrays
# Link: https://leetcode.com/problems/find-the-distance-value-between-two-arrays/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/find-the-distance-value-between-two-arrays/submissions/918263643/

class Solution:
    def findTheDistanceValue(self, arr1: List[int], arr2: List[int], d: int) -> int:
        count = 0
        for i in arr1:
            if all(abs(i - j) > d for j in arr2):
                count += 1
        return count
