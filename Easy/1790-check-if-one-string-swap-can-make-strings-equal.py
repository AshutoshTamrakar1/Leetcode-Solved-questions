# Problem: 1790. Check if One String Swap Can Make Strings Equal
# Link: https://leetcode.com/problems/check-if-one-string-swap-can-make-strings-equal/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/check-if-one-string-swap-can-make-strings-equal/submissions/897401252/

class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        l = []
        if len(s1) != len(s2):
            return False
        elif s1 == s2:
            return True
        elif sorted(s1) != sorted(s2):
            return False
        else:
            for i in range(len(s1)):
                if s1[i] == s2[i]:
                    l.append(True)
                else:
                    l.append(False)
    
        if l.count(False)!= 2:
            return False
        else:
            return True
