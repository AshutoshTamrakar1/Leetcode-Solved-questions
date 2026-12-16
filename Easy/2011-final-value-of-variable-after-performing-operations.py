# Problem: 2011. Final Value of Variable After Performing Operations
# Link: https://leetcode.com/problems/final-value-of-variable-after-performing-operations/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/final-value-of-variable-after-performing-operations/submissions/860619296/

class Solution:
    def finalValueAfterOperations(self, operations: List[str]) -> int:
        X = 0
        for i in range(0,len(operations)):
            if operations[i] == "++X" or operations[i] == "X++":
                X = X + 1
            elif operations[i] == "--X" or operations[i]=="X--":
                X = X - 1

        return X
