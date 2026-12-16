# Problem: 599. Minimum Index Sum of Two Lists
# Link: https://leetcode.com/problems/minimum-index-sum-of-two-lists/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/minimum-index-sum-of-two-lists/submissions/924336755/

class Solution:
    def findRestaurant(self, list1: List[str], list2: List[str]) -> List[str]:
        freq = {}
        for s in list1:
            if s in freq :
                freq[s] += 1
            else:
                freq[s] = 1

        for s in list2:
            if s in freq:
                freq[s] -= 1
            else:
                freq[s] = 1

        index_sum = {}
        for s, count in freq.items():
            if count == 0:
                i = list1.index(s)
                j = list2.index(s)
                index_sum[s] = i+j
        
        l = []
        for s,sum in index_sum.items():
            if sum == min(index_sum.values()):
                l.append(s)
        
        return l
