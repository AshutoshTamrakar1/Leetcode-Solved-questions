# Problem: 3019. Number of Changing Keys
# Link: https://leetcode.com/problems/number-of-changing-keys/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/number-of-changing-keys/submissions/1972389745/

class Solution:
    def countKeyChanges(self, s: str) -> int:
        s = s.lower()
        count = 0
        for i in range(1,len(s)):
            if s[i] != s[i-1]:
                count += 1
        return count
