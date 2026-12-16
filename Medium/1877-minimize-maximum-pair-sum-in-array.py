# Problem: 1877. Minimize Maximum Pair Sum in Array
# Link: https://leetcode.com/problems/minimize-maximum-pair-sum-in-array/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/minimize-maximum-pair-sum-in-array/submissions/898146514/

class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        mid = len(nums)//2
        n = sorted(nums)
        n1=n[:mid]
        n2= n[mid:]
        n2 = n2[::-1]
        op=[]
        for i in range(mid):
            op.append(n1[i] + n2[i])
        return max(op)
