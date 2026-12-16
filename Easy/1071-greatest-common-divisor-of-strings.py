# Problem: 1071. Greatest Common Divisor of Strings
# Link: https://leetcode.com/problems/greatest-common-divisor-of-strings/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/greatest-common-divisor-of-strings/submissions/1335110828?envType=study-plan-v2&envId=leetcode-75

class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        len1 = len(str1)
        len2 = len(str2)
        set_len1 = len(set(str1))
        set_len2 = len(set(str2))

        if set(str1) != set(str2):
            return ''
        
        if str1 + str2 == str2 + str1:

            while  len2 != 0:
                len1 , len2 = len2 , len1 % len2
        else :
            return ''
        
        return str1[0:len1]
