# Problem: 2491. Divide Players Into Teams of Equal Skill
# Link: https://leetcode.com/problems/divide-players-into-teams-of-equal-skill/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/divide-players-into-teams-of-equal-skill/submissions/919317617/

class Solution:
    def dividePlayers(self, skill: List[int]) -> int:
        skill = sorted(skill)
        n = len(skill)//2
        low = skill[:n]
        high = skill[n:][::-1]
        l=[]
        for i in range(n):
            l.append((low[i],high[i]))

        skl =[]
        for elem in l:
            temp = elem[0]+elem[1]
            skl.append(temp)
        
        if len(set(skl)) !=1:
            return -1

        chem =[]
        for elem in l:
            temp = elem[0]*elem[1]
            chem.append(temp)
        return sum(chem)
