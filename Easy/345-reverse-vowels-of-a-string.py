# Problem: 345. Reverse Vowels of a String
# Link: https://leetcode.com/problems/reverse-vowels-of-a-string/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/reverse-vowels-of-a-string/submissions/1340940435/

class Solution:
    def reverseVowels(self, s: str) -> str:
        l=[char for char in s]
        
        vowels = 'aeiouAEIOU'
        found = []
        for i in range(len(l)):
            if l[i] in vowels:
                found.append(l[i])
        
        rev_found = found[::-1]
        j = 0
        for i in range(len(l)):
            if l[i] in vowels:
                l[i] = rev_found[j]
                j += 1
        return ''.join(l)
