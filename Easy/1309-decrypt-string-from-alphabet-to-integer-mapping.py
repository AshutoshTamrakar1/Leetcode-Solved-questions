# Problem: 1309. Decrypt String from Alphabet to Integer Mapping
# Link: https://leetcode.com/problems/decrypt-string-from-alphabet-to-integer-mapping/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/decrypt-string-from-alphabet-to-integer-mapping/submissions/900265413/

class Solution:
    def freqAlphabets(self, s: str) -> str:
        m = {}
        x = 'a'
        for i in range(1, 27):
            m[str(i)] = x
            x = chr(ord(x) + 1)
        ans = ""
        m['']=''
        i = len(s) - 1
        while i >= 0:
            if s[i] == "#":
                temp = ""
                for j in range(i - 2, i):
                    temp += s[j]
                ans = m[str(temp)] + ans
                i -= 3
            else:
                ans = m[s[i]] + ans
                i -= 1
        return ans
