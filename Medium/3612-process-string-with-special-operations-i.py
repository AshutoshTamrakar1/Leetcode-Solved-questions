# Problem: 3612. Process String with Special Operations I
# Link: https://leetcode.com/problems/process-string-with-special-operations-i/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/process-string-with-special-operations-i/submissions/2035979055

class Solution:
    def processStr(self, s: str) -> str:
        result = ""
        for i in range(len(s)):
            if s and s[i] == "*":
                result = result[:-1]
            elif s[i] == "#":
                result = result * 2
            elif s[i] == "%":
                result = result[::-1]
            else:
                result += s[i]
        return result
