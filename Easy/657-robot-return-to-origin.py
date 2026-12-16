# Problem: 657. Robot Return to Origin
# Link: https://leetcode.com/problems/robot-return-to-origin/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/robot-return-to-origin/submissions/883198085/

class Solution:
    def judgeCircle(self, moves: str) -> bool:
        return moves.count("U") == moves.count("D") and moves.count("L") == moves.count("R")
