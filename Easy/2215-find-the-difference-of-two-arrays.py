# Problem: 2215. Find the Difference of Two Arrays
# Link: https://leetcode.com/problems/find-the-difference-of-two-arrays/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/find-the-difference-of-two-arrays/submissions/1353143784/

class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        dict1 = {}
        dict2 = {}
        for num in nums1:
            dict1[num] = dict1.get(num, 0) + 1
        for num in nums2:
            dict2[num] = dict2.get(num, 0) + 1

        a = [num for num in dict1 if num not in dict2]
        b = [num for num in dict2 if num not in dict1]

        return [a,b]
