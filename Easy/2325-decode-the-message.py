# Problem: 2325. Decode the Message
# Link: https://leetcode.com/problems/decode-the-message/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/decode-the-message/submissions/862776937/

class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        key = key.replace(" ","")
        l =[]
        for i in key:
            if i not in l:
                l.append(i)

        d ={}
        for i,j in zip(l, ascii_lowercase):
            d[i]=j
            d[" "]=' '
        return "".join(d[x]for x in message)
