# Problem: 1287. Element Appearing More Than 25% In Sorted Array
# Link: https://leetcode.com/problems/element-appearing-more-than-25-in-sorted-array/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/element-appearing-more-than-25-in-sorted-array/submissions/881301583/

class Solution:
    def findSpecialInteger(self, arr: List[int]) -> int:
        N = len(arr)
        t = N * 0.25
        c = collections.Counter(arr)
        for k,v in c.items():
            if v > t:
                return k
