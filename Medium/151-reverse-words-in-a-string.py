# Problem: 151. Reverse Words in a String
# Link: https://leetcode.com/problems/reverse-words-in-a-string/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/reverse-words-in-a-string/submissions/1338378097/

class Solution:
    def reverseWords(self, s: str) -> str:
        l = s.split()
        a = []
        for i in range(1,len(l)+1):
            a.append(l[-i])
        return ' '.join(a)
