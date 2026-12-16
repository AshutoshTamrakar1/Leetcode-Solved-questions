# Problem: 1047. Remove All Adjacent Duplicates In String
# Link: https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/submissions/869905147/

class Solution:
    def removeDuplicates(self, s: str) -> str:
        stk = []
        for ch in s:
            if stk and stk[-1] == ch:
                stk.pop()
            else:
                stk.append(ch)
        return "".join(stk)
