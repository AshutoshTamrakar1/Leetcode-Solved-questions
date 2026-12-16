# Problem: 989. Add to Array-Form of Integer
# Link: https://leetcode.com/problems/add-to-array-form-of-integer/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/add-to-array-form-of-integer/submissions/899354947/

class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        n = int(''.join(str(i) for i in num))
        return [int(i) for i in str(n+k)]
