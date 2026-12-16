# Problem: 2109. Adding Spaces to a String
# Link: https://leetcode.com/problems/adding-spaces-to-a-string/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/adding-spaces-to-a-string/submissions/885204171/

class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        ans = []
        j = 0  # spaces' index

        for i, c in enumerate(s):
            if j < len(spaces) and i == spaces[j]:
                ans.append(' ')
                j += 1
            ans.append(c)

        return ''.join(ans)
#        l = list(s)
#        for i in range(len(spaces)):
#            spaces[i] = spaces[i]+i
#            l.insert(spaces[i],' ')
#        return ''.join(l)
