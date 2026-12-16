# Problem: 2138. Divide a String Into Groups of Size k
# Link: https://leetcode.com/problems/divide-a-string-into-groups-of-size-k/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/divide-a-string-into-groups-of-size-k/submissions/884417416/

class Solution:
    def divideString(self, s: str, k: int, fill: str) -> List[str]:
        l =[]
        for i in range(0,len(s),k):
            sub = s[i:i+k]
            if len(sub) != k:
                sub = sub+(fill *(k-len(sub)))
    
            l.append(sub)

        return l
