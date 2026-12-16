# Problem: 1344. Angle Between Hands of a Clock
# Link: https://leetcode.com/problems/angle-between-hands-of-a-clock/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/angle-between-hands-of-a-clock/submissions/886408932/

class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:
        a =  abs((30*hour) - (11/2 * minutes ))
        return min(a,360-a)
