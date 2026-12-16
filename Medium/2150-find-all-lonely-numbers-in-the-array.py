# Problem: 2150. Find All Lonely Numbers in the Array
# Link: https://leetcode.com/problems/find-all-lonely-numbers-in-the-array/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/find-all-lonely-numbers-in-the-array/submissions/919273951/

class Solution:
    def findLonely(self, nums: List[int]) -> List[int]:
        d ={}
        for num in nums:
            d[num] = d.get(num,0) +1
        
        l=[]
        for num,count in d.items():
            if count == 1 and num-1 not in d.keys() and num + 1 not in d.keys():
                l.append(num)

        return l
