# Problem: 1704. Determine if String Halves Are Alike
# Link: https://leetcode.com/problems/determine-if-string-halves-are-alike/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/determine-if-string-halves-are-alike/submissions/867087738/

class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        half = len(s)/2
        a = s[slice(0,len(s)//2)]
        b = s[slice(len(s)//2,len(s))]
        vowels = 'aeiouAEIOU'
        count_a = 0
        count_b = 0
        for ch in a:
            if ch in vowels:
                count_a += 1
        count_conso_a = len(a)- count_a

        for ch in b:
            if ch in vowels:
                count_b += 1
        count_conso_b = len(b) - count_b

        if count_a == count_b and count_conso_a == count_conso_b :
            return True
        else:
            return False
