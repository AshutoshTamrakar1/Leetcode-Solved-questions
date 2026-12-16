# Problem: 1812. Determine Color of a Chessboard Square
# Link: https://leetcode.com/problems/determine-color-of-a-chessboard-square/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/determine-color-of-a-chessboard-square/submissions/867612950/

class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        position = (int(coordinates[1]) - 1) * 8 + (ord(coordinates[0]) - ord('a')) % 8
        
        is_odd_row = (int(coordinates[1])) % 2
        is_odd_column = (ord(coordinates[0]) - ord('a') + 1) % 2

        
        return (is_odd_row and not is_odd_column) or (not is_odd_row and is_odd_column)
