# Problem: 2351. First Letter to Appear Twice
# Link: https://leetcode.com/problems/first-letter-to-appear-twice/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/first-letter-to-appear-twice/submissions/911628369/

class Solution:
    def repeatedCharacter(self, s: str) -> str:
        seen = set()
        for c in s:
            if c in seen:
                return c
            else:
                seen.add(c)
