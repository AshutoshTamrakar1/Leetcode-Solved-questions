# Problem: 649. Dota2 Senate
# Link: https://leetcode.com/problems/dota2-senate/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1397250479/

class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        q = deque(list(senate))

        counted_R = 0
        counted_D = 0
        
        while len(set(q)) > 1 :
            c = q.popleft()
            if c == 'D' :
                if counted_R == 0:
                    q.append(c)
                    counted_D += 1
                else:
                    counted_R -= 1

            elif c == 'R':
                if counted_D == 0:
                    q.append(c)
                    counted_R += 1
                else:
                    counted_D -= 1

        res = q.popleft()
        if res == 'R':
            return 'Radiant'
        else:
            return "Dire"
