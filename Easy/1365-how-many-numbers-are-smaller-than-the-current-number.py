# Problem: 1365. How Many Numbers Are Smaller Than the Current Number
# Link: https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number/submissions/879336500/

class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        count = 0
        l = []
        for i in range(len(nums)):
            for j in range(len(nums)):
                if nums[i] > nums[j]:
                    count += 1
            l.append(count)
            count = 0
        return l
