# Problem: 2413. Smallest Even Multiple
# Link: https://leetcode.com/problems/smallest-even-multiple/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/smallest-even-multiple/submissions/877549814/

class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        if n % 2 == 0:
            return n
        else:
            return 2*n
