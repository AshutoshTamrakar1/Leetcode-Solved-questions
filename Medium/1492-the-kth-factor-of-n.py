# Problem: 1492. The kth Factor of n
# Link: https://leetcode.com/problems/the-kth-factor-of-n/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/the-kth-factor-of-n/submissions/907278806/

class Solution:
    def kthFactor(self, n: int, k: int) -> int:
        l = []
        for i in range(1,n*k):
            if n%i == 0:
                l.append(i)

        if k == 1:
            return 1
        elif len(l)<k:
            return -1
        else:
            return l[k-1]
