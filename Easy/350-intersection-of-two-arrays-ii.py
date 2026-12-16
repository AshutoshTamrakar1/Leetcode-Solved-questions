# Problem: 350. Intersection of Two Arrays II
# Link: https://leetcode.com/problems/intersection-of-two-arrays-ii/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/intersection-of-two-arrays-ii/submissions/1318565004?envType=daily-question&envId=2024-07-02

class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        l=[]
        num1 = sorted(nums1)
        num2 = sorted(nums2)
        i,j = 0,0
        while i<len(num1) and j< len(num2):
            if num1[i] < num2[j]:
                i += 1
            elif num1[i] > num2[j]:
                j += 1
            elif num1[i] == num2[j]:
                l.append(num1[i])
                i += 1
                j += 1
        return l
