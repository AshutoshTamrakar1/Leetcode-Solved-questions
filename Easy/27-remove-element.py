# Problem: 27. Remove Element
# Link: https://leetcode.com/problems/remove-element/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/remove-element/submissions/1972463547

class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        n = len(nums)
        k = 0
        for i in range(0,n):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k
