# Problem: 682. Baseball Game
# Link: https://leetcode.com/problems/baseball-game/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/baseball-game/submissions/883799653/

class Solution:
    def calPoints(self, operations: List[str]) -> int:
        r = []
        for i in range(len(operations)):
            if operations[i] == "+" :
                r.append(r[-1] + r[-2])
            elif operations[i] == "C":
                r.pop()
            elif operations[i] == "D":
                r.append(2 * r[-1])
            else:
                r.append(int(operations[i]))

        return sum(r)
