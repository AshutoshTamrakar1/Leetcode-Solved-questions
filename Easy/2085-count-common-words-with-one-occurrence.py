# Problem: 2085. Count Common Words With One Occurrence
# Link: https://leetcode.com/problems/count-common-words-with-one-occurrence/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/count-common-words-with-one-occurrence/submissions/914165859/

class Solution:
    def countWords(self, words1: List[str], words2: List[str]) -> int:
        s = set(words1) & set(words2)
        c=0
        for word in s:
            if words1.count(word) == 1 and words2.count(word) == 1:
                c +=1
        return c
