# Problem: 229. Majority Element II
# Link: https://leetcode.com/problems/majority-element-ii/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/majority-element-ii/submissions/909099945/

class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        t = len(nums)/3
        s = set(nums)
        l = []
        for i in s:
            if nums.count(i) > t:
                l.append(i)
        return l
