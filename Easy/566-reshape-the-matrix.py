# Problem: 566. Reshape the Matrix
# Link: https://leetcode.com/problems/reshape-the-matrix/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/reshape-the-matrix/submissions/899342843/

class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        rows = len(mat)
        cols = len(mat[0])
        n = rows * cols
        if r * c != n:
            return mat

        arr = []
        for row in mat:
            for item in row:
                arr.append(item)
        
        result = [] 
        for i in range(r):  
            result.append(arr[c*i : c* (i + 1)]) 

        return result
