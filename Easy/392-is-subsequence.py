# Problem: 392. Is Subsequence
# Link: https://leetcode.com/problems/is-subsequence/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/is-subsequence/submissions/1344036831/

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)
        i = 0
        j = 0

        while i < n and j < m:
            if s[i] == t[j]:
                i +=1
                j+=1
            else:
                j += 1

        return i == n
