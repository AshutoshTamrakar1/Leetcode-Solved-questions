# Problem: 2225. Find Players With Zero or One Losses
# Link: https://leetcode.com/problems/find-players-with-zero-or-one-losses/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/find-players-with-zero-or-one-losses/submissions/918555438/

class Solution:
    def findWinners(self, matches: List[List[int]]) -> List[List[int]]:
        winners = {}
        loosers = {}
        for i in matches:
            winners[i[0]] = winners.get(i[0],0) +1
            loosers[i[1]] = loosers.get(i[1],0) +1
        w = []
        for win,count in winners.items():
            if win not in loosers.keys():
                w.append(win)
        
        l = []
        for los,count in loosers.items():
            if count == 1:
                l.append(los)

        return [sorted(w),sorted(l)]
