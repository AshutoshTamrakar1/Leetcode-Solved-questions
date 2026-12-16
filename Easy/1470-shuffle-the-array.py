# Problem: 1470. Shuffle the Array
# Link: https://leetcode.com/problems/shuffle-the-array/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/shuffle-the-array/submissions/894938304/

class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        l=[]
        for i in range(n):
            l.append(nums[i])
            l.append(nums[i+n])
        return l
