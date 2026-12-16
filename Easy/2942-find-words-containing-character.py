# Problem: 2942. Find Words Containing Character
# Link: https://leetcode.com/problems/find-words-containing-character/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/find-words-containing-character/submissions/1972404683/

class Solution:
    def findWordsContaining(self, words: List[str], x: str) -> List[int]:
        idx = []
        for i, word in enumerate(words):
            if x in word:
                idx.append(i)
        return idx
