# Problem: 2352. Equal Row and Column Pairs
# Link: https://leetcode.com/problems/equal-row-and-column-pairs/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1354247408/

class Solution:
    def equalPairs(self, grid: List[List[int]]) -> int:
        row_list = []
        col_list = []
        freq = {}

        for row in grid:
            row_str = "_".join(str(digit) for digit in (row))
            row_list.append(row_str)

    
        rows, cols = len(grid), len(grid[0])

        for col in range(cols):
            col_str = "_".join(str(grid[row][col]) for row in range(rows))
            col_list.append(col_str)

        pair_count = 0

        for str1 in row_list:
            for str2 in col_list:
                if str1 == str2:
                    pair_count += 1

        return pair_count
