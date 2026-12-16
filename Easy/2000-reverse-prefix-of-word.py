# Problem: 2000. Reverse Prefix of Word
# Link: https://leetcode.com/problems/reverse-prefix-of-word/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/reverse-prefix-of-word/submissions/871358838/

class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        k= word.find(ch) +1
        s = word[:k]
        return s[::-1] + word[k:]
