# Problem: 2114. Maximum Number of Words Found in Sentences
# Link: https://leetcode.com/problems/maximum-number-of-words-found-in-sentences/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/maximum-number-of-words-found-in-sentences/submissions/861711635/

class Solution:
    def mostWordsFound(self, sentences: List[str]) -> int:
        l =[]
        for k in range(len(sentences)):
            strn = sentences[k]
            count=0
            for i in range(len(strn)):
                if strn[i] == " " :
                    count +=1
            l.append(count)
        return (max(l)+1)
