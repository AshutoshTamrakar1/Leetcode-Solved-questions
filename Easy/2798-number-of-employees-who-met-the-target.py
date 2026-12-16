# Problem: 2798. Number of Employees Who Met the Target
# Link: https://leetcode.com/problems/number-of-employees-who-met-the-target/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/number-of-employees-who-met-the-target/submissions/1972365742/

class Solution:
    def numberOfEmployeesWhoMetTarget(self, hours: List[int], target: int) -> int:
        count = 0
        for i in range(len(hours)):
            if hours[i] >= target:
                count += 1
        return count
