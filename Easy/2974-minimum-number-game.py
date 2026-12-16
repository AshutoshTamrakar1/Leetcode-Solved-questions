# Problem: 2974. Minimum Number Game
# Link: https://leetcode.com/problems/minimum-number-game/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1403871077/

class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        nums = sorted(nums)
        arr = []
        temp = [0] * 2
        while nums:
            temp[0] = nums.pop(0)
            temp[1] = nums.pop(0)
            
            arr.append(temp[1])
            arr.append(temp[0])
        return arr
