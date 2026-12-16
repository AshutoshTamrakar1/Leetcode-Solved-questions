# Problem: 3232. Find if Digit Game Can Be Won
# Link: https://leetcode.com/problems/find-if-digit-game-can-be-won/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/find-if-digit-game-can-be-won/submissions/1972414512/

class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:
        l1 = []
        l2 = []
        for i in nums:
            if len(str(i)) >1:
                l2.append(i)
            else:
                l1.append(i)

        return False if sum(l1) == sum(l2) else True
