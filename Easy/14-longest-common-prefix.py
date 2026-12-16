# Problem: 14. Longest Common Prefix
# Link: https://leetcode.com/problems/longest-common-prefix/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/longest-common-prefix/submissions/2163884906

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        pf = ''
        total = len(strs)
        count = 0
        firstword = strs[0]
        for i in range(min(map(len, strs))):
            for words in strs:
                if words[i] == firstword[i]:
                    count += 1

            if count == total:
                pf += firstword[i]
                count = 0
            else:
                return pf
        return pf
