# Problem: 2293. Min Max Game
# Link: https://leetcode.com/problems/min-max-game/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/min-max-game/submissions/882667640/

class Solution:
    def minMaxGame(self, nums: List[int]) -> int:
        n = len(nums)
        newnum = []
        if n == 1:
            return nums[0]
        newnum = []
        for i in range(0,n//2):
            newnum.append(max(nums[2 * i], nums[2 * i + 1]) if i & 1 else min(nums[2 * i], nums[2 * i + 1]))
        return self.minMaxGame(newnum)
