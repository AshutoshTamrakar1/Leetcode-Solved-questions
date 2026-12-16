# Problem: 1732. Find the Highest Altitude
# Link: https://leetcode.com/problems/find-the-highest-altitude/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/find-the-highest-altitude/submissions/1352168090/

class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        l = [0]
        for i in range(len(gain)):
            l.append(l[-1] + gain[i])
        return (max(l))
