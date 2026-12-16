# Problem: 2418. Sort the People
# Link: https://leetcode.com/problems/sort-the-people/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/sort-the-people/submissions/860310862/

class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        sort_h=sorted(list(zip(heights,names)),reverse=True)
        ans=[]
        for i in range(len(sort_h)):
            ans.append(sort_h[i][1])
        return ans
