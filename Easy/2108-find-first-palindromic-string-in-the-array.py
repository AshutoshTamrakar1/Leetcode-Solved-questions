# Problem: 2108. Find First Palindromic String in the Array
# Link: https://leetcode.com/problems/find-first-palindromic-string-in-the-array/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/find-first-palindromic-string-in-the-array/submissions/872088416/

class Solution:
    def firstPalindrome(self, words: List[str]) -> str:
        l = []
        for i in range(len(words)):
            if words[i] == words[i][::-1] :
                l.append(words[i])
        
        if len(l) == 0:
            return ""
        else:
            return l[0]
