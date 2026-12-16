# Problem: 1550. Three Consecutive Odds
# Link: https://leetcode.com/problems/three-consecutive-odds/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1317802814/

class Solution:
    def threeConsecutiveOdds(self, arr: List[int]) -> bool:
        odd = 0
        for i in range(len(arr)):
            if arr[i] %2 != 0:
                odd += 1
                if odd ==3:
                    return True
            elif arr[i] %2 == 0:
                odd = 0
        return False
