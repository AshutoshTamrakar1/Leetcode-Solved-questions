# Problem: 1081. Smallest Subsequence of Distinct Characters
# Link: https://leetcode.com/problems/smallest-subsequence-of-distinct-characters/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/smallest-subsequence-of-distinct-characters/submissions/930666709/

class Solution:
    def smallestSubsequence(self, s: str) -> str:
        last = {c: i for i, c in enumerate(s)}
        stack = []
        for i, c in enumerate(s):
            if c not in stack:
                while stack and stack[-1] > c and i < last[stack[-1]]:
                    stack.pop()
                stack.append(c)
        return ''.join(stack)
