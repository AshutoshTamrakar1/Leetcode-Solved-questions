# Problem: 1491. Average Salary Excluding the Minimum and Maximum Salary
# Link: https://leetcode.com/problems/average-salary-excluding-the-minimum-and-maximum-salary/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/average-salary-excluding-the-minimum-and-maximum-salary/submissions/858584591/

class Solution:
    def average(self, salary: List[int]) -> float:
        salary.remove(min(salary))
        salary.remove(max(salary))
        return sum(salary)/len(salary)
