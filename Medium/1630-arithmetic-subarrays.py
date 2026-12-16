# Problem: 1630. Arithmetic Subarrays
# Link: https://leetcode.com/problems/arithmetic-subarrays/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/arithmetic-subarrays/submissions/896172231/

class Solution:
    def checkArithmeticSubarrays(self, nums: List[int], l: List[int], r: List[int]) -> List[bool]:
        ans = []
        for i in range(len(l)):
            n = nums[l[i]:r[i]+1]
            def isAP(n):
                l = len(n)
                n.sort()
                d = n[1]-n[0]
                for j in range(l-1, 1, -1):
                    if(n[j]-n[j-1] != d):
                        return "No"
                return "Yes"
    
            if isAP(n) == "Yes":
                ans.append(True)
            else:
                ans.append(False)

        return ans
