# Problem: 1717. Maximum Score From Removing Substrings
# Link: https://leetcode.com/problems/maximum-score-from-removing-substrings/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/maximum-score-from-removing-substrings/submissions/1325137105?envType=daily-question&envId=2024-07-12

class Solution:
    def maximumGain(self, s: str, x: int, y: int) -> int:
        score = 0
        if x>y:
            highPriorityPair = 'ab'
            lowPriorityPair= 'ba'
        elif y>x:
            highPriorityPair = 'ba'
            lowPriorityPair= 'ab'

        #removing highPriorityPair
        s_after_hpp = self.removeSubstring(s, highPriorityPair)
        removedPairCounts = (len(s) - len(s_after_hpp)) // 2

        score += removedPairCounts * max(x,y)

        #removing lowPriorityPair
        s_after_lpp = self.removeSubstring(s_after_hpp, lowPriorityPair)
        removedPairCounts = (len(s_after_hpp) - len(s_after_lpp)) // 2

        score += removedPairCounts * min(x,y)

        return score

        
    def removeSubstring(self, input: str ,targetPair: str) -> str:
        stack = []
        for char in input:
            if stack and char == targetPair[1] and stack[-1] == targetPair[0]:
                stack.pop()
            else:
                stack.append(char)

        return ''.join(stack)
