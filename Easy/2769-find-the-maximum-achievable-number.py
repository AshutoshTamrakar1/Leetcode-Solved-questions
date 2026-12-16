# Problem: 2769. Find the Maximum Achievable Number
# Link: https://leetcode.com/problems/find-the-maximum-achievable-number/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/find-the-maximum-achievable-number/submissions/1972410154/

class Solution:
    def theMaximumAchievableX(self, num: int, t: int) -> int:
        return num + 2 * t
