# Problem: 1528. Shuffle String
# Link: https://leetcode.com/problems/shuffle-string/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/shuffle-string/submissions/862204965/

class Solution:
    def restoreString(self, s: str, indices: List[int]) -> str:
        l = list(s)
        z = list(zip(l, indices))
        sl = sorted(z, key=lambda x: x[1])
        string1=""
        return string1.join([i for i, j in sl])
