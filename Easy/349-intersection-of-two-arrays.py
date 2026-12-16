# Problem: 349. Intersection of Two Arrays
# Link: https://leetcode.com/problems/intersection-of-two-arrays/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/intersection-of-two-arrays/submissions/914055368/

class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        s1 = set(nums1)
        s2 = set(nums2)

        freq = {}

        for num in s1:
            freq[num] = freq.get(num, 0) + 1
        for num in s2:
            freq[num] = freq.get(num, 0) + 1

        l= []
        for num,count in freq.items():
            if count >= 2:
                l.append(num)

        return l
