# Problem: 2073. Time Needed to Buy Tickets
# Link: https://leetcode.com/problems/time-needed-to-buy-tickets/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1395335048/

class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        q = deque()
        time = 0
        for i in range(len(tickets)):
            q.append(tickets[i])


        while q[k] != 0:
            for i in range(len(q)):
                if q[i] > 0 and q[k] != 0:
                    q[i] = q[i] -1
                    time += 1
                else:
                    continue

        return time
