# Problem: 442. Find All Duplicates in an Array
# Link: https://leetcode.com/problems/find-all-duplicates-in-an-array/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/find-all-duplicates-in-an-array/submissions/916156230/

class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        d = {}
        for num in nums:
            if num in d:
                d[num] += 1
            else:
                d[num] = 1
        l=[]
        for num,count in d.items():
            if count>1:
                l.append(num)
        return l
