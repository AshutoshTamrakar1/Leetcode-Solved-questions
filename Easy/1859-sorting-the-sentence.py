# Problem: 1859. Sorting the Sentence
# Link: https://leetcode.com/problems/sorting-the-sentence/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/sorting-the-sentence/submissions/865906823/

class Solution:
    def sortSentence(self, s: str) -> str:
        temp= s.split()
        word={}
        ans=''
        for i in temp:
            word[i[-1]]= i[:-1]
        for i in sorted(word):
            ans=ans+''.join(word[i])+' '
        ans=ans[:-1]
        return ans
