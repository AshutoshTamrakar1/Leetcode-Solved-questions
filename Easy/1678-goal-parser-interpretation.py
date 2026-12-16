# Problem: 1678. Goal Parser Interpretation
# Link: https://leetcode.com/problems/goal-parser-interpretation/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/goal-parser-interpretation/submissions/862217963/

class Solution:
    def interpret(self, command: str) -> str:
        return command.replace('()', 'o').replace('(al)', 'al')
