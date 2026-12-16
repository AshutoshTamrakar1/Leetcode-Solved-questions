# Problem: 1768. Merge Strings Alternately
# Link: https://leetcode.com/problems/merge-strings-alternately/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/merge-strings-alternately/submissions/868654637/

import itertools
class Solution:
    def mergeAlternately(self, word1, word2):
        ans=""
        for i, j in itertools.zip_longest(word1, word2, fillvalue=""):
          ans=ans+i+j
        return ans
