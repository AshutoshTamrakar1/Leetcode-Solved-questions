# Problem: 1588. Sum of All Odd Length Subarrays
# Link: https://leetcode.com/problems/sum-of-all-odd-length-subarrays/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/sum-of-all-odd-length-subarrays/submissions/898743376/

class Solution:
    def sumOddLengthSubarrays(self, arr: List[int]) -> int:
        n = len(arr)
        subarr= []
        for i in range(n):
            for j in range(i+1,n+1):
                if (j-i) %2:
                    subarr.append(sum(arr[i:j]))
        return sum(subarr)
