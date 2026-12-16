# Problem: 1451. Rearrange Words in a Sentence
# Link: https://leetcode.com/problems/rearrange-words-in-a-sentence/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/rearrange-words-in-a-sentence/submissions/868209532/

class Solution:
    def arrangeWords(self, text: str) -> str:
        l = text.split()
        lenl = list(map(len, text.split()))
        dic = list(zip(lenl,l))
        dic = sorted(dic, key = lambda x: x[0])
        ml = []
        for i in range(len(dic)):
            ml = ml + [dic[i][1]]
        return " ".join(ml).lower().capitalize()
