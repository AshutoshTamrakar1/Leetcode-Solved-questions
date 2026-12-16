# Problem: 1408. String Matching in an Array
# Link: https://leetcode.com/problems/string-matching-in-an-array/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/string-matching-in-an-array/submissions/893491423/

class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        l=[]
        for i in range(len(words)):
            for j in range(len(words)):
                if i != j and words[i].find(words[j]) != -1:
                    l.append(words[j])
        return set(l)
