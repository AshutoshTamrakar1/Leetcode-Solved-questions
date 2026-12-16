# Problem: 1455. Check If a Word Occurs As a Prefix of Any Word in a Sentence
# Link: https://leetcode.com/problems/check-if-a-word-occurs-as-a-prefix-of-any-word-in-a-sentence/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/check-if-a-word-occurs-as-a-prefix-of-any-word-in-a-sentence/submissions/892809241/

class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        k = len(searchWord)
        l = sentence.split()
        ans = []
        for i in range(len(l)):
            if l[i].startswith(searchWord):
                return i+1
        
        return -1
